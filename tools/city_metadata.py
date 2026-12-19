#!/usr/bin/env python3
"""Copy the City's field definitions into each collection's ``table:columns``.

The City of Philadelphia keeps a metadata catalog at https://metadata.phila.gov.
Most OpenDataPhilly records link to it. For each table of a dataset (the
catalog calls it a "representation") it lists every field with a definition.

For each collection this script:

1. finds the collection's OpenDataPhilly page (its "Original source" link) and
   the metadata catalog links in that page's jkan record
2. reads every representation of the linked datasets, with their fields
3. picks the representation whose field names best match the collection's
   columns
4. writes each matched field's definition as the column ``description`` and
   adds a ``describedby`` link to the representation page

It also writes a JSON report with the dataset and representation descriptions,
the columns that have no definition, and the fields that match no column. Use
the report to revise a collection description or its AGENTS.md field notes.

The refresh keeps the descriptions (stac_versions.add_version). Run this
again after a source adds columns.

    python3 tools/city_metadata.py --report report.json [--cache DIR] [--only a,b] [--dry-run]

The catalog is served by Knack. Its public page API needs no account; the key
"knack" is the documented value for a public view.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stac_versions as stac  # noqa: E402
from coverage import records  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
SOURCES = ROOT / "tools" / "sources.json"
APP = "550c60d00711ffe12e9efc64"
API = "https://api.knackhq.com/v1/pages"
SITE = "https://metadata.phila.gov/#home/datasetdetails/{}/representationdetails/{}/"
DATASET_ID = re.compile(r"metadata\.phila\.gov/.*?datasetdetails/([0-9a-f]{24})")
REP_ID = re.compile(r"representationdetails/([0-9a-f]{24})")
TITLE = "City of Philadelphia metadata catalog"
# A representation must match this share of its fields to count as the table.
MIN_SHARE = 0.3
# Fields that nearly every table has. They do not show which table it is.
YEAR = re.compile(r"\b(?:19|20)\d\d\b")
GENERIC = {"objectid", "shape", "shape_area", "shape_length", "shape__area", "shape__length",
           "shape.area", "shape.len", "shape_leng", "the_geom", "cartodb_id", "globalid", "id"}


def clean(value: object) -> str:
    """Plain text from a Knack value, which can hold HTML."""
    text = re.sub(r"<br\s*/?>|</p>|</li>|</div>", " ", str(value or ""), flags=re.I)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", text)).split())


class Knack:
    """The public page views of the metadata catalog, cached on disk."""

    def __init__(self, cache: Path | None, pause: float = 0.5):
        self.cache, self.pause = cache, pause
        if cache:
            cache.mkdir(parents=True, exist_ok=True)

    def get(self, path: str, **params) -> dict:
        url = f"{API}/{path}" + (f"?{urllib.parse.urlencode(params)}" if params else "")
        name = re.sub(r"[^\w.-]", "_", f"{path}_{urllib.parse.urlencode(params)}") + ".json"
        if self.cache and (self.cache / name).exists():
            return json.loads((self.cache / name).read_text(encoding="utf-8"))
        request = urllib.request.Request(url, headers={
            "X-Knack-Application-Id": APP, "X-Knack-REST-API-Key": "knack"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(request, timeout=60) as response:
                    data = json.load(response)
                break
            except OSError:
                if attempt == 3:
                    raise
                time.sleep(5 * (attempt + 1))
        time.sleep(self.pause)
        if self.cache:
            (self.cache / name).write_text(json.dumps(data), encoding="utf-8")
        return data

    def dataset(self, dataset_id: str) -> dict:
        return self.get(f"scene_141/views/view_281/records/{dataset_id}")

    def representations(self, dataset_id: str) -> list[dict]:
        return self.get("scene_141/views/view_283/records",
                        datasetdetails_id=dataset_id, rows_per_page=1000)["records"]

    def fields(self, rep_id: str) -> list[dict]:
        rows = self.get("scene_142/views/view_287/records",
                        representationdetails_id=rep_id, rows_per_page=1000)["records"]
        return [{"name": clean(r.get("field_17")), "label": clean(r.get("field_188")),
                 "description": clean(r.get("field_20")), "type": clean(r.get("field_165"))}
                for r in rows]


def links_in(value: object) -> list[str]:
    """Every metadata catalog URL anywhere in a jkan record."""
    if isinstance(value, dict):
        return [u for v in value.values() for u in links_in(v)]
    if isinstance(value, list):
        return [u for v in value for u in links_in(v)]
    return re.findall(r"https?://metadata\.phila\.gov/\S+?(?=[\s)\"'\]]|$)", str(value))


def key(name: str) -> str:
    return name.strip().lower()


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def choose(columns: list[str], candidates: list[dict], title: str = "") -> dict | None:
    """The representation whose field names best match the columns, or None.

    Each candidate is {"id", "name", "linked", "fields"}. The most matched
    fields win. A tie goes to the name closer to the collection title, then
    to a linked representation. A table named for another year than the title is skipped:
    Council Districts (2016) has more of the 2024 columns than (2024) has.
    With no match, the only linked representation is the answer, for its link.
    """
    names = {key(c) for c in columns} - GENERIC
    # Only the words that tell the candidates apart, such as a year.
    shared = set.intersection(*(words(r.get("name", "")) for r in candidates)) if candidates else set()
    best, best_score = None, (0, 0, False)
    for rep in candidates:
        fields = {key(f["name"]) for f in rep["fields"] if f["name"]} - GENERIC
        hits = len(fields & names)
        if hits < 2 or hits < MIN_SHARE * len(fields):
            continue
        # A table of another year is the wrong table: "(2016)" for a 2024 title.
        if YEAR.findall(title) and set(YEAR.findall(rep.get("name", ""))) - set(YEAR.findall(title)):
            continue
        own = words(rep.get("name", "")) - shared
        score = (hits, len(own & words(title)) - len(own - words(title)), rep["linked"])
        if score > best_score:
            best, best_score = rep, score
    linked = [rep for rep in candidates if rep["linked"]]
    return best or (linked[0] if len(linked) == 1 else None)


def apply(doc: dict, rep: dict, dataset_id: str) -> tuple[int, list[str]]:
    """Write the definitions into ``doc``. Return the count and the undefined columns."""
    defined = {key(f["name"]): f["description"] for f in rep["fields"] if f["description"]}
    written, missing = 0, []
    for column in doc.get("table:columns", []):
        text = defined.get(key(column["name"]))
        if text:
            column["description"] = text
            written += 1
        elif column["name"] not in ("geometry", "cartodb_id", "the_geom"):
            missing.append(column["name"])
    href = SITE.format(dataset_id, rep["id"])
    doc["links"] = [l for l in doc["links"] if l.get("title") != TITLE]
    doc["links"].append({"rel": "describedby", "href": href, "type": "text/html",
                         "title": TITLE})
    return written, missing


def source_page(doc: dict) -> str | None:
    for link in doc.get("links", []):
        if link.get("rel") == "via" and "opendataphilly.org/datasets/" in link.get("href", ""):
            return link["href"]
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--only", help="comma-separated collection ids")
    parser.add_argument("--dry-run", action="store_true", help="write the report only")
    args = parser.parse_args()

    ids = list(json.loads(SOURCES.read_text(encoding="utf-8"))["collections"])
    if args.only:
        ids = [i for i in ids if i in set(args.only.split(","))]
    by_slug = {r["slug"]: r for r in records()}
    knack = Knack(args.cache)
    report = {}
    for collection in ids:
        path = CATALOG / stac.rel(CATALOG, collection) / "collection.json"
        doc = json.loads(path.read_text(encoding="utf-8"))
        page = source_page(doc)
        slug = page.rstrip("/").rsplit("/", 1)[-1] if page else None
        urls = links_in(by_slug.get(slug, {}))
        entry = {"page": page, "metadata_links": urls}
        report[collection] = entry
        if not urls:
            entry["status"] = "no metadata link"
            continue
        linked_reps = {m for u in urls for m in REP_ID.findall(u)}
        candidates, datasets = [], {}
        for dataset_id in dict.fromkeys(m for u in urls for m in DATASET_ID.findall(u)):
            try:
                ds = knack.dataset(dataset_id)
                reps = knack.representations(dataset_id)
            except OSError as error:
                entry.setdefault("errors", []).append(f"{dataset_id}: {error}")
                continue
            datasets[dataset_id] = clean(ds.get("field_97"))
            for rep in reps:
                candidates.append({"id": rep["id"], "dataset": dataset_id,
                                   "name": clean(rep.get("field_7")),
                                   "description": clean(rep.get("field_47")),
                                   "linked": rep["id"] in linked_reps,
                                   "fields": knack.fields(rep["id"])})
        columns = [c["name"] for c in doc.get("table:columns", [])]
        rep = choose(columns, candidates, doc.get("title", ""))
        entry["representations"] = [c["name"] for c in candidates]
        if not rep:
            entry["status"] = "no representation matches the columns"
            continue
        written, missing = apply(doc, rep, rep["dataset"])
        names = {key(c) for c in columns}
        entry.update({
            "status": "ok", "representation": rep["name"],
            "dataset_description": datasets.get(rep["dataset"], ""),
            "representation_description": rep["description"],
            "described": written, "undefined_columns": missing,
            "unmatched_fields": [f["name"] for f in rep["fields"]
                                 if f["name"] and key(f["name"]) not in names],
            "fields": rep["fields"],
        })
        if not args.dry_run:
            stac.write_json(path, doc)
        print(f"{collection}: {written}/{len(columns)} columns from {rep['name']!r}", flush=True)

    args.report.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    counts = {}
    for entry in report.values():
        counts[entry["status"]] = counts.get(entry["status"], 0) + 1
    print(counts)
    return 0


if __name__ == "__main__":
    two = [{"name": "a"}, {"name": "b"}]
    assert choose(["objectid", "shape", "a"], [
        {"id": "g", "name": "", "linked": False, "fields": [{"name": "OBJECTID"}, {"name": "SHAPE"}]},
    ]) is None
    assert choose(["A", "b", "c"], [
        {"id": "x", "linked": False, "fields": [{"name": "a"}, {"name": "z"}]},
        {"id": "y", "linked": True, "fields": two + [{"name": "q"}]},
    ])["id"] == "y"
    assert choose(["a", "b"], [
        {"id": "2016", "name": "City Council Districts (2016)", "linked": True, "fields": two},
        {"id": "2024", "name": "Council Districts (2024)", "linked": True, "fields": two},
    ], "City Council Districts (2024)")["id"] == "2024"
    assert choose(["x"], [{"id": "only", "name": "", "linked": True, "fields": two}])["id"] == "only"
    assert clean("Q1 = Jan<br>Q2 = Apr &amp; May") == "Q1 = Jan Q2 = Apr & May"
    sys.exit(main())
