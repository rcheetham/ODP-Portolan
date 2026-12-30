#!/usr/bin/env python3
"""The refresh pipeline's offline contract.

Three parts of tools/refresh.py decide what a reader later sees, and each one
is checked here without network access:

- ``decide``: a collection is due only when the source edited its rows after
  the current version, and only after ``min_days``.
- ``check_styles.check``: a missing column, an empty match branch, an empty
  step class, or a new unstyled value each fail.
- ``stac_versions``: the Collection's current asset points at
  ``<coll>.parquet``. A new version moves the previous one to an archive
  asset at ``versions/<version>.parquet`` with its checksum intact. The root
  Catalog's ``updated`` follows the newest Collection.

Needs pyarrow and duckdb.

Run: python3 tests/test_refresh.py
"""
import json
import sys
import tempfile
from datetime import datetime, timezone
from importlib.util import find_spec
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

errors: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


missing = [m for m in ("duckdb", "pyarrow") if find_spec(m) is None]
if missing:
    print(f"error  {', '.join(missing)} not installed; this gate checks nothing")
    print("       pip install -r tools/requirements-refresh.txt")
    raise SystemExit(1)

import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402

import check_styles  # noqa: E402
import stac_versions as stac  # noqa: E402
from arcgis import SourceState  # noqa: E402
from refresh import decide  # noqa: E402

# --- decide -------------------------------------------------------------
NOW = datetime(2026, 10, 20, 7, 0, tzinfo=timezone.utc)
WEEKLY = {"min_days": 7}


def probe(edited: str) -> SourceState:
    return SourceState("x", "u", edited, 1)


summary = {"created": "2026-10-10T07:00:00Z",
           "odp:source_updated": "2026-10-09T12:00:00Z"}

due, why = decide("x", WEEKLY, probe("2026-10-15T00:00:00Z"), None, {}, NOW)
check(due and "no version" in why, "a collection with no version is due")

due, why = decide("x", WEEKLY, probe("2026-10-09T12:00:00Z"), summary, {}, NOW)
check(not due and "unchanged" in why, f"an unedited source is skipped: {why}")

due, _ = decide("x", WEEKLY, probe("2026-10-15T00:00:00Z"), summary, {}, NOW)
check(due, "an edit after the current version, past min_days, is due")

recent = dict(summary, **{"created": "2026-10-16T07:00:00Z"})
due, why = decide("x", WEEKLY, probe("2026-10-19T00:00:00Z"), recent, {}, NOW)
check(not due and "2026-10-23" in why, f"min_days holds the version: {why}")

state = {"x": {"source_updated": "2026-10-15T00:00:00Z"}}
due, why = decide("x", WEEKLY, probe("2026-10-15T00:00:00Z"), summary, state, NOW)
check(not due, f"an edit already checked as a no-op is skipped: {why}")

baseline = dict(summary, **{"odp:source_updated": None})
due, _ = decide("x", WEEKLY, probe("2026-10-15T00:00:00Z"), baseline, {}, NOW)
check(due, "a version with no source date is due once min_days pass")


# --- check_styles ---------------------------------------------------------
def parquet(path: Path, **columns) -> str:
    pq.write_table(pa.table(columns), path)
    return str(path)


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    styles = tmp / "catalog" / "c" / "styles"
    styles.mkdir(parents=True)
    (styles / "default.json").write_text(json.dumps({"layers": [{"paint": {
        "fill-color": ["match", ["get", "code"], [1, 2], "#a", 3, "#b", "#ccc"],
        "fill-opacity": ["step", ["get", "rank"], 0.1, 0.5, 0.9],
    }}]}))
    catalog = tmp / "catalog"
    (catalog / "c" / "collection.json").write_text("{}")

    old = parquet(tmp / "old.parquet", code=[1, 2, 3, 9], rank=[0.1, 0.6, 0.2, 0.7])
    good = parquet(tmp / "good.parquet", code=[1, 2, 3, 9], rank=[0.2, 0.8, 0.3, 0.6])
    check(check_styles.check("c", good, old, catalog) == [],
          "data that keeps every branch and class passes")

    empty_branch = parquet(tmp / "e.parquet", code=[1, 2, 9], rank=[0.2, 0.8, 0.1])
    found = check_styles.check("c", empty_branch, old, catalog)
    check(any("branch 3" in p for p in found), f"an empty branch fails: {found}")

    empty_class = parquet(tmp / "s.parquet", code=[1, 2, 3], rank=[0.1, 0.2, 0.3])
    found = check_styles.check("c", empty_class, old, catalog)
    check(any("holds no row" in p for p in found), f"an empty class fails: {found}")

    new_value = parquet(tmp / "n.parquet", code=[1, 2, 3, 9, 7], rank=[0.1, 0.6, 0.1, 0.6, 0.1])
    found = check_styles.check("c", new_value, old, catalog)
    check(any("new value 7" in p for p in found), f"a new value fails: {found}")
    check(not any("value 9" in p for p in found),
          "a value that fell to the fallback before is left alone")

    gone = parquet(tmp / "g.parquet", rank=[0.1, 0.6])
    found = check_styles.check("c", gone, old, catalog)
    check(any("column is gone" in p for p in found), f"a lost column fails: {found}")


# --- versions in the Collection ---------------------------------------------
BASE = "https://data.example.org/acct/product"

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    catalog = tmp / "catalog"
    (catalog / "c").mkdir(parents=True)
    (catalog / "c" / "collection.json").write_text(json.dumps({
        "type": "Collection", "id": "c", "stac_extensions": [],
        "links": [{"rel": "root", "href": "../catalog.json"},
                  {"rel": "item", "href": "./versions/old.json"}],
        "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]},
                   "temporal": {"interval": [[None, None]]}},
        "assets": {"c": {"href": f"{BASE}/c/c.parquet", "roles": ["data"]}},
        "table:row_count": 0,
    }))
    check(stac.current(catalog, "c") is None, "no version before the first")

    rows = {"2026-10-01": [1, 2, 3], "2026-10-08": [1, 2, 3, 4, 5]}
    sums = {}
    for label, ids in rows.items():
        current = tmp / f"{label}.parquet"
        pq.write_table(pa.table({"id": ids}), current)
        sums[label] = stac.multihash(current)
        stac.add_version(catalog=catalog, collection="c", version=label,
                         parquet=current, pmtiles=None, public_base=BASE,
                         source_updated=f"{label}T01:00:00Z",
                         created=f"{label}T07:00:00Z",
                         extra={"odp:content_hash": f"h-{label}"},
                         update_frequency="weekly", frequency_source="s")
        if label == "2026-10-01":  # as tools/city_metadata.py writes it
            doc = json.loads((catalog / "c" / "collection.json").read_text())
            doc["table:columns"][0]["description"] = "The record id."
            (catalog / "c" / "collection.json").write_text(json.dumps(doc))

    coll = json.loads((catalog / "c" / "collection.json").read_text())
    check(coll["table:columns"][0].get("description") == "The record id.",
          "a new version keeps the column descriptions")
    now = coll["assets"]["c"]
    old = coll["assets"].get("version-2026-10-01", {})

    check(now["href"] == f"{BASE}/c/c.parquet", "the current asset keeps its URL")
    check(now["version"] == "2026-10-08", "the current asset names its version")
    check(now["file:checksum"] == sums["2026-10-08"], "the current checksum is new")
    check(now["odp:content_hash"] == "h-2026-10-08", "the content hash moves forward")
    check(now["roles"] == ["data"], "the current asset keeps its roles")
    check(old.get("href") == f"{BASE}/c/versions/2026-10-01.parquet",
          "the superseded version points at versions/")
    check(old.get("roles") == ["archive"], "the superseded version is an archive")
    check(old.get("file:checksum") == sums["2026-10-01"],
          "the archive keeps the checksum it had when current")
    check(old.get("table:row_count") == 3, "the archive keeps its row count")
    check(stac.versions(catalog, "c") == ["2026-10-01", "2026-10-08"],
          "versions lists every version, oldest first")
    check(stac.archive_path(tmp / "stage", "c", "2026-10-01")
          == tmp / "stage" / "c" / "versions" / "2026-10-01.parquet",
          "archives stage under versions/")
    check(coll["version"] == "2026-10-08", "the collection names the current version")
    check(coll["table:row_count"] == 5, "the row count is the current version's")
    check(coll["extent"]["temporal"]["interval"]
          == [["2026-10-01T01:00:00Z", "2026-10-08T01:00:00Z"]],
          "the temporal extent spans the versions")
    check(not any(l["rel"] == "item" for l in coll["links"]),
          "no per-version item links remain")
    check(stac.next_version(catalog, "c", "2026-10-08") == "2026-10-08-2",
          "a repeated day gets a suffix, never a reused version")

    # --- the root Catalog follows its newest Collection --------------------
    (catalog / "d").mkdir()
    (catalog / "d" / "collection.json").write_text(json.dumps(
        {"type": "Collection", "id": "d", "updated": "2026-09-01T00:00:00Z"}))
    root = catalog / "catalog.json"
    root.write_text(json.dumps({"type": "Catalog", "id": "r",
                                "updated": "2026-08-26T00:00:00Z"}))
    stac.stamp_catalog(catalog)
    check(json.loads(root.read_text())["updated"] == "2026-10-08T07:00:00Z",
          "the root Catalog takes the newest Collection's updated")
    before = root.read_text()
    stac.stamp_catalog(catalog)
    check(root.read_text() == before, "a second stamp changes nothing")

# --- a collection inside a topic subcatalog ---------------------------------
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    catalog = tmp / "catalog"
    (catalog / "topic" / "n").mkdir(parents=True)
    (catalog / "topic" / "n" / "collection.json").write_text(json.dumps({
        "type": "Collection", "id": "n", "stac_extensions": [], "links": [],
        "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]},
                   "temporal": {"interval": [[None, None]]}},
        "assets": {"n": {"href": "placeholder", "roles": ["data"]}},
    }))
    check(stac.rel(catalog, "n") == "topic/n", "rel finds a nested collection")
    for label in ("2026-10-01", "2026-10-08"):
        current = tmp / f"{label}.parquet"
        pq.write_table(pa.table({"id": [1]}), current)
        stac.add_version(catalog=catalog, collection="n", version=label,
                         parquet=current, pmtiles=None, public_base=BASE,
                         source_updated=None, created=f"{label}T07:00:00Z",
                         extra={}, update_frequency="weekly", frequency_source="s")
    coll = json.loads((catalog / "topic" / "n" / "collection.json").read_text())
    check(coll["assets"]["n"]["href"] == f"{BASE}/topic/n/n.parquet",
          "a nested current asset carries the topic in its URL")
    check(coll["assets"]["version-2026-10-01"]["href"]
          == f"{BASE}/topic/n/versions/2026-10-01.parquet",
          "a nested archive carries the topic in its URL")
    (catalog / "catalog.json").write_text(json.dumps({"type": "Catalog"}))
    (catalog / "topic" / "catalog.json").write_text(json.dumps({"type": "Catalog"}))
    stac.stamp_catalog(catalog)
    check(json.loads((catalog / "topic" / "catalog.json").read_text()).get("updated")
          == "2026-10-08T07:00:00Z", "a topic Catalog takes its newest Collection's updated")

# --- An entry with its own org_url overrides the catalog default ----------
import arcgis  # noqa: E402

two = {"org_url": "https://a/rest/services",
       "collections": {"x": {"service": "X"},
                       "y": {"service": "Y", "org_url": "https://b/rest/services"}}}
if arcgis.layer_url(two, "x") != "https://a/rest/services/X/FeatureServer/0":
    errors.append(f"default org_url: {arcgis.layer_url(two, 'x')}")
if arcgis.layer_url(two, "y") != "https://b/rest/services/Y/FeatureServer/0":
    errors.append(f"entry org_url: {arcgis.layer_url(two, 'y')}")

# --- A probe that fails fails only its own collection ----------------------
import os  # noqa: E402

import refresh  # noqa: E402

names = list(arcgis.load_sources()["collections"])[:2]
real_probe = refresh.arcgis.probe


def flaky_probe(sources, name):
    if name == names[0]:
        raise OSError("HTTP Error 504: Gateway Timeout")
    return SourceState(name, "u", "2000-01-01T00:00:00Z", 1)


with tempfile.TemporaryDirectory() as tmp:
    report_path = Path(tmp) / "report.json"
    old_argv, old_env = sys.argv, os.environ.get("PUBLISH_DATA_DIR")
    sys.argv = ["refresh.py", "--dry-run", "--only", ",".join(names), "--report", str(report_path)]
    os.environ["PUBLISH_DATA_DIR"] = tmp
    refresh.arcgis.probe = flaky_probe
    try:
        code = refresh.main()
    finally:
        refresh.arcgis.probe, sys.argv = real_probe, old_argv
        if old_env is None:
            os.environ.pop("PUBLISH_DATA_DIR")
        else:
            os.environ["PUBLISH_DATA_DIR"] = old_env
    got = json.loads(report_path.read_text()) if report_path.exists() else {}
    if code != 1 or got.get(names[0], {}).get("status") != "error" or names[1] not in got:
        errors.append(f"failed probe: exit {code}, report {got}")

# --- Carto: the probe, a changed row count, and min_days from the last check --
carto_sources = {"org_url": "https://a/rest/services", "collections": {
    "c": {"source": "carto", "table": "imm_dang", "edit_col": "mostrecentinvestigation", "min_days": 7},
    "n": {"source": "carto", "table": "shootings", "min_days": 7}}}
asked = []
real_get_json = arcgis.get_json


def canned(url, params=None):
    if params["q"].endswith("LIMIT 0"):
        return {"fields": {"cartodb_id": {}, "the_geom": {}, "a": {}}}
    asked.append(params["q"])
    row = {"n": 121}
    if "max(" in params["q"]:
        row["edited"] = "2026-12-01T05:00:00Z"
    return {"rows": [row]}


arcgis.get_json = canned
try:
    got = arcgis.probe(carto_sources, "c")
    bare = arcgis.probe(carto_sources, "n")
finally:
    arcgis.get_json = real_get_json
if asked[0] != ("SELECT count(*) AS n, max(mostrecentinvestigation) AS edited FROM imm_dang"
                " WHERE NOT (the_geom IS NULL AND a IS NULL)"):
    errors.append(f"carto probe query: {asked[0]}")
if (got.count, got.data_last_edit) != (121, "2026-12-01T05:00:00Z"):
    errors.append(f"carto probe: {got}")
if not bare.layer_url.endswith("FROM%20shootings") or bare.data_last_edit < "2026-12-01":
    errors.append(f"carto probe without edit_col: {bare}")

counted = dict(summary, **{"table:row_count": 5})
due, why = decide("x", WEEKLY, SourceState("x", "u", "2026-10-09T12:00:00Z", 6), counted, {}, NOW)
if not due or "row count" not in why:
    errors.append(f"changed row count not due: {why}")
due, _ = decide("x", WEEKLY, SourceState("x", "u", "2026-10-09T12:00:00Z", 5), counted, {}, NOW)
if due:
    errors.append("unchanged row count and edit time were due")
recently = {"x": {"source_updated": "2026-10-09T12:00:00Z", "checked": "2026-10-18T07:00:00Z"}}
due, why = decide("x", WEEKLY, SourceState("x", "u", "2026-10-20T07:00:00Z", 5), counted, recently, NOW)
if due:
    errors.append(f"min_days did not run from the last check: {why}")

# A file: the probe takes the newest jkan link and its Last-Modified time,
# and reports no row count. decide then goes by the edit time only.
class Reply:
    def __init__(self, body=b"", headers=None):
        self.body, self.headers = body, headers or {}
    def read(self):
        return self.body
    def __enter__(self):
        return self
    def __exit__(self, *exc):
        return False


opened = []
def fake_open(request, timeout=None):
    url = getattr(request, "full_url", request)
    opened.append(url)
    if "opendataphilly-jkan" in url:
        return Reply(b"url: https://p.org/json/H202501.geojson\nurl: https://p.org/json/H202511.geojson")
    return Reply(headers={"Last-Modified": "Thu, 06 Nov 2025 17:28:48 GMT"})


real_open = arcgis.urllib.request.urlopen
arcgis.urllib.request.urlopen = fake_open
try:
    got = arcgis.probe({"collections": {"f": {
        "source": "file", "url": "https://p.org/json/H202401.geojson",
        "jkan_match": r"https://p\.org/json/H\d+\.geojson",
        "frequency_source": "https://opendataphilly.org/datasets/h/", "min_days": 7}}}, "f")
finally:
    arcgis.urllib.request.urlopen = real_open
if (got.layer_url, got.data_last_edit, got.count) != (
        "https://p.org/json/H202511.geojson", "2025-11-06T17:28:48Z", None):
    errors.append(f"file probe: {got}")
due, why = decide("x", WEEKLY, SourceState("x", "u", "2026-10-09T12:00:00Z", None), counted, {}, NOW)
if due:
    errors.append(f"unchanged file was due: {why}")
due, why = decide("x", WEEKLY, SourceState("x", "u", "2026-10-15T00:00:00Z", None), counted, {}, NOW)
if not due or "row count" in why:
    errors.append(f"edited file not due by its edit time: {why}")

# --- yearly collections ---------------------------------------------------
yearly_sources = {"collections": {"y": {"source": "carto", "table": "t", "mode": "yearly",
                                        "date_col": "d", "edit_col": "e", "min_days": 1}}}
arcgis.get_json = lambda url, params: {"fields": {"a": {}}} if params["q"].endswith("LIMIT 0") else {"rows": [
    {"y": 2025, "n": 4, "edited": "2025-12-30T00:00:00Z"},
    {"y": 2026, "n": 2, "edited": "2026-12-15T05:00:00-05:00"},
    {"y": None, "n": 1, "edited": None}]}
try:
    got = arcgis.probe(yearly_sources, "y")
finally:
    arcgis.get_json = real_get_json
if got.count != 7 or got.data_last_edit != "2026-12-15T10:00:00Z" or \
        got.years[stac.NULL_YEAR] != {"count": 1, "edited": None}:
    errors.append(f"yearly probe: {got}")

# A yearly file table has one source file per year. Each year has the edit
# time of its own file and no count, so only an edit makes an old year due.
school = {"source": "file", "kind": "table", "mode": "yearly", "min_days": 1,
          "columns": {"code": "VARCHAR", "n": "BIGINT", "year_label": "VARCHAR", "src": "VARCHAR"},
          "rename": {"StudentCount": "n"},
          "files": {"2023-2024": {"url": "https://s/a.csv", "lacks": ["src"]},
                    "2024-2025": {"url": "https://s/b.csv", "lacks": ["src"], "null": ".",
                                  "set": {"year_label": "2024-2025"}}}}
real_modified = arcgis.last_modified
arcgis.last_modified = lambda url: {"https://s/a.csv": "2026-01-01T00:00:00Z",
                                    "https://s/b.csv": "2026-02-01T00:00:00Z"}[url]
try:
    got = arcgis.probe({"collections": {"s": school}}, "s")
finally:
    arcgis.last_modified = real_modified
if got.years != {"2023-2024": {"count": None, "edited": "2026-01-01T00:00:00Z"},
                 "2024-2025": {"count": None, "edited": "2026-02-01T00:00:00Z"}} or \
        got.data_last_edit != "2026-02-01T00:00:00Z":
    errors.append(f"yearly file probe: {got}")
held = {y: {"table:row_count": 2, "odp:source_updated": "2026-01-01T00:00:00Z"} for y in got.years}
if set(refresh.due_years(got, held, {})) != {"2024-2025"}:
    errors.append(f"yearly file due years: {refresh.due_years(got, held, {})}")

with tempfile.TemporaryDirectory() as tmp:
    import extract as year_extract
    tmp = Path(tmp)
    # A renamed header, a header that wraps, a leading zero, a wrong label and a blank row.
    (tmp / "b.csv").write_text('Code,StudentCount,"Year\n_Label"\n0101,5,2023-2024\n0102,.,2024-2025\n,,\n')
    real_fetch, year_extract.fetch = year_extract.fetch, lambda url, workdir: tmp / "b.csv"
    try:
        year_extract.download_year(school, "2024-2025", tmp, tmp / "o.parquet")
        rows = pq.read_table(tmp / "o.parquet").to_pylist()
        if rows != [{"code": "0101", "n": 5, "year_label": "2024-2025", "src": None},
                    {"code": "0102", "n": None, "year_label": "2024-2025", "src": None}]:
            errors.append(f"yearly file rows: {rows}")
        for text in ("Code,StudentCount\n1,2\n", "Code,StudentCount,Year_Label,Extra\n1,2,3,4\n"):
            (tmp / "b.csv").write_text(text)
            try:
                year_extract.download_year(school, "2024-2025", tmp, tmp / "o.parquet")
                errors.append(f"a column change passed silently: {text!r}")
            except RuntimeError:
                pass
    finally:
        year_extract.fetch = real_fetch

# Several files of one year, a known bad row, amounts, dates and a point.
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    mixed = {"columns": {"id": "VARCHAR", "day": "DATE", "paid": "DECIMAL(18,2)", "x": "DOUBLE", "y": "DOUBLE",
                         "stage": "VARCHAR"},
             "dates": ["%Y-%m-%d", "%m/%d/%Y"], "money": ["paid"],
             "point": {"x": "x", "y": "y", "box": [-76, 39, -74, 41]},
             "files": {"2020": {"parts": [
                 {"url": "a", "set": {"stage": "actual"}, "lacks": ["stage"], "encoding": "cp1252", "extra": ["junk"]},
                 {"url": "b", "set": {"stage": "adopted"}, "lacks": ["stage"],
                  "fix": [{"match": {"id": "3"}, "set": {"paid": "(1,007.00)"}}]}]}}}
    (tmp / "a.csv").write_bytes("id,day,paid,x,y,junk\rcaf\u00e9,2020-01-02,\"$1,234.50\",-75,40,\r2,1/3/2020, -   ,-99,40,\r"
                                .encode("cp1252"))
    (tmp / "b.csv").write_text("id,day,paid,x,y\n3,,0.00.5,,\n")
    def local_fetch(url, workdir):
        target = workdir / f"{url}.csv"
        target.write_bytes((tmp / f"{url}.csv").read_bytes())
        return target
    real_fetch, year_extract.fetch = year_extract.fetch, local_fetch
    try:
        year_extract.download_year(mixed, "2020", tmp / "", tmp / "o.parquet")
        rows = [(r["id"], str(r["day"]), str(r["paid"]), r["stage"], r["geometry"] is not None)
                for r in pq.read_table(tmp / "o.parquet").to_pylist()]
        if rows != [("caf\u00e9", "2020-01-02", "1234.50", "actual", True), ("2", "2020-01-03", "0.00", "actual", False),
                    ("3", "None", "-1007.00", "adopted", False)]:
            errors.append(f"mixed year rows: {rows}")
        (tmp / "b.csv").write_text("id,day,paid,x,y\n4,,1,,\n")
        try:
            year_extract.download_year(mixed, "2020", tmp, tmp / "o.parquet")
            errors.append("a fix that matches no row passed silently")
        except RuntimeError:
            pass
    finally:
        year_extract.fetch = real_fetch

# A year of a zipped shapefile gets the columns of the entry. Another column stops it.
# CI's light install has no geometry packages, so the check runs with the refresh tools only.
import importlib.util  # noqa: E402
if importlib.util.find_spec("geopandas"):
    with tempfile.TemporaryDirectory() as tmp:
        import shutil

        import geopandas
        from shapely.geometry import LineString
        tmp = Path(tmp)
        lines = {"columns": {"ELEVATION": "INTEGER", "FCODE": "INTEGER"}, "rename": {"ELEV": "ELEVATION"},
                 "files": {"1996": {"url": "a", "lacks": ["FCODE"]}}}

        def zipped_line(**columns):
            """A zipped shapefile of one line at City Hall, in the source's projection."""
            folder = Path(tempfile.mkdtemp(dir=tmp))
            shape = LineString([(2692000, 235000), (2693000, 235000)])
            geopandas.GeoDataFrame({k: [v] for k, v in columns.items()}, geometry=[shape], crs=2272).to_file(folder / "a.shp")
            return Path(shutil.make_archive(str(tmp / folder.name), "zip", folder))
        real_fetch = year_extract.fetch
        try:
            year_extract.fetch = lambda url, workdir: zipped_line(ELEV=90.0)
            got = year_extract.download_year_shapes(lines, "1996", Path(tempfile.mkdtemp(dir=tmp)), tmp / "o.parquet")
            table = pq.read_table(tmp / "o.parquet")
            if got != (0, 0) or table.column_names != ["geometry", "ELEVATION", "FCODE", "bbox"] or \
                    table.select(["ELEVATION", "FCODE"]).to_pylist() != [{"ELEVATION": 90, "FCODE": None}]:
                errors.append(f"yearly shapefile rows: {got} {table}")
            west, south, east, north = json.loads(
                pq.ParquetFile(tmp / "o.parquet").metadata.metadata[b"geo"])["columns"]["geometry"]["bbox"]
            if not (-75.3 < west < east < -74.9 and 39.8 < south <= north < 40.2):
                errors.append(f"yearly shapefile extent: {west} {south} {east} {north}")
            lines["files"]["1996"]["where"] = "ELEV % 20 = 0"
            year_extract.download_year_shapes(lines, "1996", Path(tempfile.mkdtemp(dir=tmp)), tmp / "o.parquet")
            if pq.read_table(tmp / "o.parquet").num_rows:
                errors.append("where kept a row that it must leave out")
            year_extract.fetch = lambda url, workdir: zipped_line(ELEV=90.0, other=1)
            try:
                year_extract.download_year_shapes(lines, "1996", Path(tempfile.mkdtemp(dir=tmp)), tmp / "o.parquet")
                errors.append("a new shapefile column passed silently")
            except RuntimeError:
                pass
        finally:
            year_extract.fetch = real_fetch

# early_through folds the early years into one year, labelled with its last.
early_sources = {"collections": {"y": dict(yearly_sources["collections"]["y"], early_through=2025)}}
arcgis.get_json = lambda url, params: {"fields": {"a": {}}} if params["q"].endswith("LIMIT 0") else {"rows": [
    {"y": 2019, "n": 3, "edited": None}, {"y": 2025, "n": 4, "edited": "2025-12-30T00:00:00Z"},
    {"y": 2026, "n": 2, "edited": "2026-12-15T05:00:00-05:00"}, {"y": None, "n": 1, "edited": None}]}
try:
    got = arcgis.probe(early_sources, "y")
finally:
    arcgis.get_json = real_get_json
if got.years != {"2025": {"count": 7, "edited": "2025-12-30T00:00:00Z"},
                 "2026": {"count": 2, "edited": "2026-12-15T10:00:00Z"},
                 stac.NULL_YEAR: {"count": 1, "edited": None}} or got.count != 10:
    errors.append(f"early_through probe: {got}")
from extract import year_filter  # noqa: E402
import extract as extract_module  # noqa: E402

# A date more than FUTURE_DAYS ahead goes to the no-date year. The year that
# holds the cutoff ends at it.
real_cutoff = extract_module.future_cutoff
extract_module.future_cutoff = lambda: "2027-01-19"
try:
    if year_filter("d", "2027") != "d >= '2027-01-01' AND d < '2027-01-19'" or \
            year_filter("d", stac.NULL_YEAR) != "(d IS NULL OR d >= '2027-01-19')":
        errors.append("future cutoff year filter")
finally:
    extract_module.future_cutoff = real_cutoff
arcgis_cutoff = arcgis.future_cutoff
arcgis.future_cutoff = lambda: "2027-01-19"
arcgis.get_json = lambda url, params: {"features": [
    {"attributes": {"d": "2026-05-01", "n": 2}}, {"attributes": {"d": "2029-03-01", "n": 1}},
    {"attributes": {"d": None, "n": 4}}]}
try:
    got = arcgis.arcgis_years("u", {"objectIdField": "oid"}, "d", "2026-12-01T00:00:00Z")
finally:
    arcgis.get_json, arcgis.future_cutoff = real_get_json, arcgis_cutoff
if {y: v["count"] for y, v in got.items()} != {"2026": 2, stac.NULL_YEAR: 5}:
    errors.append(f"a future date did not go to the no-date year: {got}")
if year_filter("d", "2025", 2025) != "d < '2026-01-01'" or \
        year_filter("d", "2026", 2025) != "d >= '2026-01-01' AND d < '2027-01-01'":
    errors.append("early_through year filter")

# An ArcGIS service without editingInfo reports the current time, so it is
# due every min_days.
arcgis.get_json = lambda url, params=None: {"count": 9} if params else {"fields": []}
try:
    got = arcgis.probe({"org_url": "https://o", "collections": {"a": {"service": "S", "min_days": 7}}}, "a")
finally:
    arcgis.get_json = real_get_json
if got.count != 9 or got.data_last_edit < "2026-12-01":
    errors.append(f"arcgis probe without editingInfo: {got}")

# An ArcGIS yearly table: text dates and epoch dates sum by year, and only
# the two newest years carry the service edit time.
arcgis.get_json = lambda url, params: {"features": [
    {"attributes": {"d": "2019-05-21", "n": 3}}, {"attributes": {"d": "2019-11-05", "n": 2}},
    {"attributes": {"d": 1704067200000, "n": 4}}, {"attributes": {"d": "2023-11-07", "n": 1}},
    {"attributes": {"d": None, "n": 6}}]}
try:
    got = arcgis.arcgis_years("u", {"objectIdField": "oid"}, "d", "2026-01-02T00:00:00Z")
finally:
    arcgis.get_json = real_get_json
check(got == {"2019": {"count": 5, "edited": None},
              "2024": {"count": 4, "edited": "2026-01-02T00:00:00Z"},
              "2023": {"count": 1, "edited": "2026-01-02T00:00:00Z"},
              stac.NULL_YEAR: {"count": 6, "edited": None}}, f"arcgis yearly probe: {got}")

import extract as extractor  # noqa: E402

# A source that adds a column re-extracts every year. One that changes a type stops.
old_cols = [{"name": "a", "type": "string"}, {"name": "b", "type": "int64"}]
check(refresh.only_added(old_cols, [old_cols[0], {"name": "n", "type": "string"}, old_cols[1]]),
      "an added column is accepted")
check(not refresh.only_added(old_cols, [old_cols[0], {"name": "b", "type": "string"}]),
      "a changed type is not an added column")
check(not refresh.only_added(old_cols, old_cols[:1] + [{"name": "n", "type": "int64"}]),
      "a dropped column is not an added column")

if extractor.year_filter("d", "2025") != "d >= '2025-01-01' AND d < '2026-01-01'" or \
        extractor.year_filter("d", stac.NULL_YEAR) != f"(d IS NULL OR d >= '{arcgis.future_cutoff()}')":
    errors.append("year_filter")

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    # One year with no values in a column, one with whole numbers only:
    # both come out with the same columns, order and types.
    path = tmp / "a.parquet"
    pq.write_table(pa.table({"geometry": pa.array([b"x"]), "n": pa.array([1]),
                             "s": pa.nulls(1)}).replace_schema_metadata({"geo": "{}"}), path)
    types = {"s": pa.string(), "n": pa.float64(), "t": pa.timestamp("us", "UTC")}
    extractor.cast_columns(path, types)
    schema = pq.read_schema(path)
    check(schema.names == ["s", "n", "t", "geometry"], "cast keeps the source column order")
    check([schema.field(n).type for n in types] == list(types.values()), "cast sets the source types")
    check(schema.metadata.get(b"geo") == b"{}", "cast keeps the GeoParquet metadata")

    catalog = tmp / "catalog"
    (catalog / "y").mkdir(parents=True)
    (catalog / "y" / "collection.json").write_text(json.dumps({
        "type": "Collection", "id": "y", "title": "Y", "stac_extensions": [], "links": [],
        "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]}, "temporal": {"interval": [[None, None]]}},
        "assets": {}, "partition:file_count": 0}))
    for label, year, ids in [("2026-12-01", "2025", [1, 2]), ("2026-12-01", "2026", [3]),
                             ("2026-12-08", "2026", [3, 4])]:
        f = tmp / f"{label}-{year}.parquet"
        pq.write_table(pa.table({"id": ids}), f)
        stac.add_version(catalog=catalog, collection="y", version=label, year=year, parquet=f,
                         pmtiles=None, public_base=BASE, source_updated=None,
                         created=f"{label}T07:00:00Z", extra={"odp:content_hash": f"h{ids}"},
                         update_frequency="daily", frequency_source="s")
    coll = json.loads((catalog / "y" / "collection.json").read_text())
    years = stac.years(catalog, "y")
    check(sorted(years) == ["2025", "2026"], "each year is one asset")
    check(years["2026"]["href"] == f"{BASE}/y/year=2026/y.parquet", "a year sits in its Hive folder")
    check(years["2025"]["version"] == "2026-12-01", "an unchanged year keeps its version")
    old = coll["assets"].get("version-2026-2026-12-01", {})
    check(old.get("href") == f"{BASE}/y/versions/2026/2026-12-01.parquet"
          and old.get("roles") == ["archive"], "a changed year archives under versions/<year>/")
    check(coll["table:row_count"] == 4 and coll["partition:file_count"] == 2,
          "the collection counts the rows and files of every year")
    check(stac.versions(catalog, "y") == ["2026-12-01", "2026-12-08"], "versions lists each label once")
    check(stac.newest_data(coll, "y")["href"].endswith("year=2026/y.parquet"), "newest_data is the newest year")
    check(coll["assets"]["y-2025"]["title"] == "Y, 2025", "a year asset is titled with its year")
    f = tmp / "early.parquet"
    pq.write_table(pa.table({"id": [0, 1, 2]}), f)
    stac.add_version(catalog=catalog, collection="y", version="2026-12-09", year="2025", span="2025 and earlier",
                     parquet=f, pmtiles=None, public_base=BASE, source_updated=None,
                     created="2026-12-09T07:00:00Z", extra={"odp:content_hash": "h0"},
                     update_frequency="daily", frequency_source="s")
    check(stac.load(catalog, "y")["assets"]["y-2025"]["title"] == "Y, 2025 and earlier",
          "an early_through year is retitled")

    # The collection bbox is the union of the year bboxes, so it shrinks.
    (catalog / "z").mkdir()
    (catalog / "z" / "collection.json").write_text(json.dumps({
        "type": "Collection", "id": "z", "title": "Z", "stac_extensions": [], "links": [],
        "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]}, "temporal": {"interval": [[None, None]]}},
        "assets": {}}))
    for label, year, box in [("2026-12-01", "2024", [-80.5, 0, -75, 42.2]),
                             ("2026-12-01", "2025", [-75.2, 39.9, -75.1, 40.0]),
                             ("2026-12-08", "2024", [-75.3, 39.9, -75.0, 40.1])]:
        f = tmp / f"z-{label}-{year}.parquet"
        geo = json.dumps({"columns": {"geometry": {"bbox": box}}})
        pq.write_table(pa.table({"id": [1]}).replace_schema_metadata({"geo": geo}), f)
        stac.add_version(catalog=catalog, collection="z", version=label, year=year, parquet=f,
                         pmtiles=None, public_base=BASE, source_updated=None,
                         created=f"{label}T07:00:00Z", extra={}, update_frequency="daily",
                         frequency_source="s")
    z = json.loads((catalog / "z" / "collection.json").read_text())
    check(z["extent"]["spatial"]["bbox"] == [[-75.3, 39.9, -75.0, 40.1]],
          f"a re-extracted year shrinks the collection bbox: {z['extent']['spatial']['bbox']}")

    # A retired year becomes an archive asset and leaves the totals.
    key = stac.retire_year(catalog=catalog, collection="z", year="2025", public_base=BASE,
                           created="2026-12-18T07:00:00Z")
    z = json.loads((catalog / "z" / "collection.json").read_text())
    check(key == "z/year=2025/z.parquet", f"retire_year key: {key}")
    check("z-2025" not in z["assets"] and z["partition:file_count"] == 1
          and z["table:row_count"] == 1, "a retired year leaves the current assets")
    check(z["assets"].get("version-2025-2026-12-01", {}).get("href")
          == f"{BASE}/z/versions/2025/2026-12-01.parquet", "a retired year is archived")

    # A year without odp:bbox gets one from an unchanged extract.
    z["assets"]["z-2024"].pop("odp:bbox")
    z["extent"]["spatial"]["bbox"] = [[-80.5, 0, 0, 42.2]]
    (catalog / "z" / "collection.json").write_text(json.dumps(z))
    f = tmp / "z-same.parquet"
    geo = json.dumps({"columns": {"geometry": {"bbox": [-75.3, 39.9, -75.0, 40.1]}}})
    pq.write_table(pa.table({"id": [1]}).replace_schema_metadata({"geo": geo}), f)
    stac.note_bbox(catalog=catalog, collection="z", year="2024", parquet=f)
    z = json.loads((catalog / "z" / "collection.json").read_text())
    check(z["extent"]["spatial"]["bbox"] == [[-75.3, 39.9, -75.0, 40.1]]
          and z["assets"]["z-2024"]["version"] == "2026-12-08",
          f"note_bbox shrinks the bbox and keeps the version: {z['extent']['spatial']['bbox']}")

    probe_y = SourceState("y", "u", "x", 5, {"2025": {"count": 2, "edited": None},
                                             "2026": {"count": 3, "edited": None},
                                             "2024": {"count": 1, "edited": None}})
    due = refresh.due_years(probe_y, years, {})
    check(due == {"2024": "new year", "2025": "recent year",
                  "2026": "row count changed from 2 to 3"}, f"due_years: {due}")
    years["2023"] = {"table:row_count": 1}
    check(refresh.due_years(probe_y, years, {}).get("2023") == refresh.GONE,
          "a year missing from the source is reported")
    edited = SourceState("y", "u", "x", 4, {"2025": {"count": 2, "edited": "2026-12-10T00:00:00Z"}})
    check(refresh.due_years(edited, {"2025": years["2025"]}, {"2025": "2026-12-10T00:00:00Z"}) == {},
          "an edit already checked is not due again")

# Repair empties a failed geocode and keeps the row.
with tempfile.TemporaryDirectory() as tmp:
    import pyarrow as pa
    import pyarrow.parquet as pq
    import shapely
    from extract import repair_geometries
    pts = [shapely.Point(-75.16, 39.95), shapely.Point(0, 0), shapely.Point(-80.5, 42.2), None]
    b = [None if g is None else shapely.bounds(g) for g in pts]
    bbox = pa.StructArray.from_arrays(
        [pa.array([None if x is None else float(x[i]) for x in b]) for i in range(4)],
        ["xmin", "ymin", "xmax", "ymax"], mask=pa.array([g is None for g in pts]))
    path = Path(tmp) / "g.parquet"
    pq.write_table(pa.table({"point_x": [-75.16, 0.0, -80.5, None],
                             "geometry": [None if g is None else shapely.to_wkb(g) for g in pts],
                             "bbox": bbox}).replace_schema_metadata(
        {"geo": json.dumps({"columns": {"geometry": {"bbox": [-80.5, 0, 0, 42.2]}}})}), path)
    got = repair_geometries(path, [-75.30, 39.85, -74.94, 40.15])
    check(got == (0, 1, 2), f"repair counts (repaired, nulls, emptied): {got}")
    t = pq.read_table(path)
    check(t.num_rows == 4, "repair keeps every row")
    check(t.column("geometry").null_count == 3 and t.column("bbox").null_count == 3,
          "0,0 and out-of-envelope geometries become null, with their bbox")
    check(t.column("point_x").to_pylist() == [-75.16, 0.0, -80.5, None],
          "repair keeps the source coordinate columns")
    geo_bbox = json.loads(t.schema.metadata[b"geo"])["columns"]["geometry"]["bbox"]
    check(geo_bbox == [-75.16, 39.95, -75.16, 39.95], f"repair shrinks the file bbox: {geo_bbox}")
    check(repair_geometries(path) == (0, 3, 0), "a second repair changes nothing")

# Point layers keep their points at city zoom; other layers keep the defaults.
with tempfile.TemporaryDirectory() as tmp:
    import pyarrow as pa
    import pyarrow.parquet as pq

    def geo_file(name, kinds, rows):
        geo = json.dumps({"columns": {"geometry": {"geometry_types": kinds}}})
        path = Path(tmp) / name
        pq.write_table(pa.table({"id": range(rows)}).replace_schema_metadata({"geo": geo}), path)
        return path

    check(refresh.point_args(geo_file("a", ["Point"], 10)) == ["-r1"], "a small point layer keeps every point")
    check(refresh.point_args(geo_file("b", ["Point"], refresh.ALL_POINTS_MAX + 1)) == ["-B12"],
          "a large point layer thins from zoom 12")
    check(refresh.point_args(geo_file("c", ["Polygon"], 10)) == [], "a polygon layer keeps the defaults")
    check(refresh.point_args(geo_file("d", [], 10)) == [], "unknown geometry keeps the defaults")

if errors:
    print("\n".join(f"error  {e}" for e in errors))
    raise SystemExit(1)
# A file table: every row sets the types, and a ZIP without a .prj needs crs.
import tempfile  # noqa: E402
import zipfile  # noqa: E402

import duckdb  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    csv = tmp / "late.csv"
    csv.write_text("code,n\n" + "".join(f"{i},{i}\n" for i in range(5000)) + "ZP-1,7\n")
    out = tmp / "late.parquet"
    extractor.download_table(csv.as_uri(), tmp, out)
    kinds = dict(duckdb.sql(f"SELECT column_name, column_type FROM (DESCRIBE '{out.as_posix()}')").fetchall())
    assert kinds == {"code": "VARCHAR", "n": "BIGINT"}, kinds
    archive = tmp / "shape.zip"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("a/roads.shp", b"")
        z.writestr("a/roads.dbf", b"")
    try:
        extractor.unzip_shapefile(archive, tmp, None, None)
        raise AssertionError("a shapefile without .prj and without crs must fail")
    except RuntimeError as e:
        assert "set crs" in str(e), e
    import importlib.util
    if importlib.util.find_spec("pyproj"):  # the refresh installs it with gpio. CI does not.
        shp = extractor.unzip_shapefile(archive, tmp / "w2", None, "EPSG:2272")
        assert "Pennsylvania_South" in shp.with_suffix(".prj").read_text()
    # A ZIP that holds one file geodatabase and no shapefile returns the .gdb folder.
    gdb_zip = tmp / "soils.zip"
    with zipfile.ZipFile(gdb_zip, "w") as z:
        z.writestr("g/soils.gdb/a00000001.gdbtable", b"")
    gdb = extractor.unzip_shapefile(gdb_zip, tmp / "w3", "MUPOLYGON", None)
    assert gdb.name == "soils.gdb" and gdb.is_dir(), gdb

if find_spec("rasterio"):  # the refresh installs it. CI does not.
    import numpy as np
    import rasterio
    from rasterio.transform import from_origin

    # A classified raster becomes a COG with a color table, and add_version records a .tif.
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        src = tmp / "src.tif"
        with rasterio.open(src, "w", driver="GTiff", width=600, height=600, count=1, dtype="uint8",
                           crs="EPSG:2272", transform=from_origin(2690000, 240000, 10, 10), nodata=255) as w:
            w.write(np.tile(np.arange(1, 4, dtype="uint8"), (600, 200)), 1)
        extractor.fetch = lambda url, wd: src
        cog = tmp / "lc.tif"
        extractor.make_cog("x", tmp, cog, {"classes": [{"value": 1, "color_hint": "2E7D32"}]})
        with rasterio.open(cog) as r:
            assert r.colormap(1)[1][:3] == (46, 125, 50) and r.overviews(1), r.profile
            assert "STATISTICS_MEAN" in r.tags(1), r.tags(1)
        cat = tmp / "catalog" / "environment" / "lc"
        cat.mkdir(parents=True)
        (cat / "collection.json").write_text(json.dumps({
            "id": "lc", "title": "LC", "stac_extensions": [], "links": [],
            "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]}, "temporal": {"interval": [[None, None]]}},
            "assets": {"lc": {"href": "x", "type": stac.COG, "roles": ["data"]}}}))
        stac.add_version(catalog=tmp / "catalog", collection="lc", version="2026-01-01", parquet=cog,
                         pmtiles=None, public_base="https://b", source_updated=None,
                         created="2026-01-01T00:00:00Z", extra={}, update_frequency="x", frequency_source="x")
        doc = json.loads((cat / "collection.json").read_text())
        a = doc["assets"]["lc"]
        assert a["href"] == "https://b/environment/lc/lc.tif" and a["proj:code"] == "EPSG:2272", a
        assert "table:row_count" not in a and "table:columns" not in doc, doc
        assert -76 < doc["extent"]["spatial"]["bbox"][0][0] < -74, doc["extent"]

    # A 1-bit raster in a ZIP is read in place and becomes 8-bit.
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        with rasterio.open(tmp / "c.tif", "w", driver="GTiff", width=600, height=600, count=1, dtype="uint8",
                           NBITS=1, crs="EPSG:5070", transform=from_origin(1700000, 2050000, 1, 1)) as w:
            w.write(np.tile(np.array([0, 1], dtype="uint8"), (600, 300)), 1)
        with zipfile.ZipFile(tmp / "c.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(tmp / "c.tif", "c.tif")
        extractor.fetch = lambda url, wd: tmp / "c.zip"
        extractor.make_cog("x", tmp, tmp / "cog.tif", {
            "stream": "c.tif", "cog_options": {"PREDICTOR": "NO", "LEVEL": 9},
            "classes": [{"value": 0, "color_hint": "FFFFFF"}, {"value": 1, "color_hint": "2E7D32"}]})
        with rasterio.open(tmp / "cog.tif") as r:
            check(r.read(1)[0, :4].tolist() == [0, 1, 0, 1] and r.colormap(1)[1][:3] == (46, 125, 50)
                  and "NBITS" not in r.tags(1, ns="IMAGE_STRUCTURE"), "a streamed 1-bit raster keeps its pixels")
        check(not (tmp / "unzipped").exists(), "a streamed raster is not unpacked")

        # Windows compresses a large member with Deflate64. The zipfile module cannot write it.
        import inflate64
        import struct
        import zlib
        raw = (tmp / "c.tif").read_bytes()
        deflater = inflate64.Deflater()
        packed = deflater.deflate(raw) + deflater.flush()
        fields = struct.pack("<HHHHHIIIHH", 45, 0, 9, 0, 0x21, zlib.crc32(raw), len(packed), len(raw), 5, 0)
        local = b"PK\x03\x04" + fields + b"c.tif" + packed
        central = b"PK\x01\x02" + struct.pack("<H", 45) + fields + struct.pack("<HHHII", 0, 0, 0, 0, 0) + b"c.tif"
        (tmp / "d64.zip").write_bytes(local + central + b"PK\x05\x06" + struct.pack(
            "<HHHHIIH", 0, 0, 1, 1, len(central), len(local), 0))
        extractor.fetch = lambda url, wd: tmp / "d64.zip"
        extractor.make_cog("x", tmp, tmp / "d64.tif", {
            "stream": "c.tif", "nodata": 0, "classes": [{"value": 1, "color_hint": "2E7D32"}]})
        with rasterio.open(tmp / "d64.tif") as r:
            check(r.read(1)[0, :4].tolist() == [0, 1, 0, 1] and r.nodata == 0,
                  "a Deflate64 raster keeps its pixels and marks its background")
        check(zipfile.ZipFile(tmp / "repacked.zip").testzip() is None and not (tmp / "d64.zip").exists(),
              "the repacked ZIP replaces the download")

        # A projection without a code gets the code that the entry names. A different one is an error.
        wkt = rasterio.CRS.from_epsg(5070).to_wkt().replace(',AUTHORITY["EPSG","5070"]', "").replace(
            "NAD83 / Conus Albers", "Albers of the source")
        with rasterio.open(tmp / "nocode.tif", "w", driver="GTiff", width=600, height=600, count=1, dtype="uint8",
                           crs=rasterio.CRS.from_wkt(wkt), transform=from_origin(1700000, 2050000, 1, 1)) as w:
            w.write(np.tile(np.array([0, 1], dtype="uint8"), (600, 300)), 1)
        nocode = {"stream": "nocode.tif", "nodata": 0, "crs": "EPSG:5070",
                  "classes": [{"value": 1, "color_hint": "2E7D32"}]}

        def zipped(url, wd):
            with zipfile.ZipFile(tmp / "nocode.zip", "w", zipfile.ZIP_DEFLATED) as z:
                z.write(tmp / "nocode.tif", "nocode.tif")
            return tmp / "nocode.zip"
        extractor.fetch = zipped
        with rasterio.open(tmp / "nocode.tif") as r:
            check(r.crs.to_epsg() is None, "the source projection has no code")
        extractor.make_cog("x", tmp, tmp / "named.tif", nocode)
        with rasterio.open(tmp / "named.tif") as r:
            check(r.crs.to_epsg() == 5070, "the COG names the code of the projection")
        try:
            extractor.make_cog("x", tmp, tmp / "wrong.tif", {**nocode, "crs": "EPSG:2272"})
            check(False, "a different projection is an error")
        except RuntimeError as e:
            check("EPSG:2272" in str(e), "a different projection is an error")

    # Elevations from a folder of tiles. The joined raster keeps each value, and every
    # empty pixel gets the nodata value of the entry.
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)

        def tile(name, left, value):
            pixels = np.full((600, 600), value, dtype="float32")
            pixels[:100] = -9999
            with rasterio.open(tmp / f"{name}.tif", "w", driver="GTiff", width=600, height=600, count=1,
                               dtype="float32", crs="EPSG:2272", transform=from_origin(left, 240000, 3, 3),
                               nodata=-9999) as w:
                w.write(pixels, 1)
            with zipfile.ZipFile(tmp / f"{name}.zip", "w") as z:
                z.write(tmp / f"{name}.tif", f"{name}.tif")
        tile("a", 2690000, 10.25)
        tile("b", 2690000 + 1800, 20.5)
        real_list, extractor.folder_files = extractor.folder_files, lambda url: {f"{url}{n}.zip": "" for n in "ab"}
        extractor.fetch = lambda url, wd: tmp / url.rsplit("/", 1)[1]
        dem = {"nodata": -32767, "crs": "EPSG:2272"}
        (tmp / "w").mkdir()
        extractor.make_cog("https://x/tiles/", tmp / "w", tmp / "dem.tif", dem)
        with rasterio.open(tmp / "dem.tif") as r:
            row = r.read(1)[:, [0, 599, 600, 1199]]
            check(row[0].tolist() == [-32767] * 4 and row[100].tolist() == [10.25, 10.25, 20.5, 20.5],
                  f"joined tiles keep their values: {row[[0, 100]]}")
            check(r.nodata == -32767 and r.shape == (600, 1200) and r.tags(ns="IMAGE_STRUCTURE")["PREDICTOR"] == "3",
                  "a raster of decimals has the entry's nodata value and predictor 3")
        tile("b", 2690000 + 1801, 20.5)
        (tmp / "w2").mkdir()
        try:
            extractor.make_cog("https://x/tiles/", tmp / "w2", tmp / "off.tif", dem)
            check(False, "a tile off the grid is an error")
        except RuntimeError as e:
            check("does not match" in str(e), "a tile off the grid is an error")
        extractor.folder_files = real_list

        # Only the named files of a remote ZIP are read.
        import io

        class RangeReply(io.BytesIO):
            status, headers = 206, {"Content-Length": str((tmp / "a.zip").stat().st_size)}

        def ranged(request, timeout):
            data = (tmp / "a.zip").read_bytes()
            if request.get_method() == "HEAD":
                return RangeReply()
            start, end = request.headers["Range"].removeprefix("bytes=").split("-")
            return RangeReply(data[int(start):int(end) + 1])
        import urllib.request
        real_open, urllib.request.urlopen = urllib.request.urlopen, ranged
        try:
            extractor.fetch_members("https://x/a.zip", r"a\.t", tmp / "some")
            check((tmp / "some" / "a.tif").read_bytes() == (tmp / "a.tif").read_bytes(), "a file of a remote ZIP is whole")
            try:
                extractor.fetch_members("https://x/a.zip", r"nothing", tmp / "none")
                check(False, "a pattern without a match is an error")
            except RuntimeError:
                pass
        finally:
            urllib.request.urlopen = real_open

    # One raster per year. No average includes a code or nodata, and every pixel keeps its value.
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        src = tmp / "src.tiff"
        pixels = np.full((1200, 1200), 40, dtype="uint8")
        pixels[:, 600:] = 255
        pixels[::2, :600] = 60
        pixels[1::2, 1:600:2] = 254
        with rasterio.open(src, "w", driver="GTiff", width=1200, height=1200, count=1, dtype="uint8",
                           crs="EPSG:5070", transform=from_origin(1700000, 2050000, 30, 30)) as w:
            w.write(pixels, 1)
        extractor.fetch = lambda url, wd: src
        entry = {"kind": "raster", "source": "file", "mode": "yearly", "nodata": 255, "overview_skip": [254],
                 "files": {y: {"url": "x", "start": f"{y}-06-01T00:00:00Z", "end": f"{y}-09-01T00:00:00Z"}
                           for y in ("2020", "2021")}}
        cat = tmp / "catalog" / "environment" / "tc"
        cat.mkdir(parents=True)
        (cat / "collection.json").write_text(json.dumps({
            "id": "tc", "title": "TC", "stac_extensions": [], "links": [], "assets": {},
            "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]}, "temporal": {"interval": [[None, None]]}}}))
        ctx = refresh.Context({"public_base": "https://b", "publish_dir": str(tmp / "catalog"),
                               "data_dir": str(tmp / "data")}, {"collections": {"tc": {
                                   **entry, "update_frequency": "x", "frequency_source": "x"}}},
                              datetime(2026, 1, 2, tzinfo=timezone.utc))
        probe = arcgis.SourceState("tc", "x", "2023-01-01T00:00:00Z", None,
                                   {y: {"count": None, "edited": "2023-01-01T00:00:00Z"} for y in entry["files"]})
        in_sync, refresh.assert_in_sync = refresh.assert_in_sync, lambda *a: None
        detail = refresh.refresh_years(ctx, "tc", probe, {})
        check(detail == "version 2026-01-02: 2020, 2021", f"both years of a raster are recorded: {detail}")
        cog = tmp / "data" / "environment" / "tc" / "year=2021" / "tc.tif"
        with rasterio.open(cog) as r:
            check((r.read(1) == pixels).all() and r.nodata == 255, "a year's COG keeps every pixel")
        with rasterio.open(cog, OVERVIEW_LEVEL=0) as r:
            seen = set(np.unique(r.read(1)).tolist())
        check(seen == {53, 255}, f"an overview averages 60, 60 and 40, without 254: {seen}")
        doc = json.loads((cat / "collection.json").read_text())
        check([l["href"] for l in doc["links"]] == ["./year=2020/tc-2020.json", "./year=2021/tc-2021.json"]
              and not doc["assets"], f"one Item per raster, and no collection asset: {doc}")
        check(doc["extent"]["temporal"]["interval"] == [["2020-06-01T00:00:00Z", "2021-09-01T00:00:00Z"]],
              f"the extent spans the imagery dates: {doc['extent']}")
        a = json.loads((cat / "year=2021" / "tc-2021.json").read_text())["assets"]["data"]
        check(a["href"] == "https://b/environment/tc/year=2021/tc.tif" and a["nodata"] == 255
              and "table:row_count" not in a, f"a raster year asset: {a}")
        ctx.force = True
        again = refresh.refresh_years(ctx, "tc", probe, {})
        check(again == "rows unchanged in 2020, 2021", f"a forced run of the same raster: {again}")
        ctx.force = False
        ctx.now, ctx.stamp = datetime(2026, 2, 2, tzinfo=timezone.utc), "2026-02-02T00:00:00Z"
        pixels[0, 0] = 77
        with rasterio.open(src, "r+") as w:
            w.write(pixels, 1)
        real, refresh.archive_current = refresh.archive_current, lambda *a, **k: None
        probe.years["2021"]["edited"] = "2026-02-01T00:00:00Z"
        detail = refresh.refresh_years(ctx, "tc", probe, {})
        refresh.archive_current = real
        item = json.loads((cat / "year=2021" / "tc-2021.json").read_text())
        old = item["assets"].get("version-2021-2026-01-02", {})
        check(detail == "version 2026-02-02: 2021" and old.get("roles") == ["archive"]
              and old["href"] == "https://b/environment/tc/versions/2021/2026-01-02.tif",
              f"a changed raster year archives its outgoing file: {detail} {list(item['assets'])}")
        check(stac.versions(tmp / "catalog", "tc") == ["2026-01-02", "2026-02-02"], "Items hold the versions")
        refresh.assert_in_sync = in_sync

# A GTFS release replaces every table at once, and the release before it is archived whole.
with tempfile.TemporaryDirectory() as d:
    tmp = Path(d)
    coll = tmp / "catalog" / "transportation" / "g"
    coll.mkdir(parents=True)
    (coll / "collection.json").write_text(json.dumps({
        "id": "g", "title": "G", "stac_extensions": [], "links": [],
        "extent": {"spatial": {"bbox": [[0, 0, 1, 1]]}, "temporal": {"interval": [[None, None]]}},
        "table:columns": [], "assets": {"g": {"href": "x", "type": "application/zip", "roles": ["source"]}}}))
    feed = tmp / "g.zip"
    feed.write_bytes(b"feed")
    tables = {}
    for name in ("stops", "routes"):
        tables[name] = tmp / f"{name}.parquet"
        pq.write_table(pa.table({f"{name[:-1]}_id": ["001"]}), tables[name])

    def release(label):
        stac.add_gtfs_version(catalog=tmp / "catalog", collection="g", version=label, feed=feed,
                              tables=tables, pmtiles=None, public_base="https://b",
                              source_updated=None, created=f"{label}T00:00:00Z",
                              extra={"odp:feed_version": "v1"}, update_frequency="x",
                              frequency_source="x")
        return json.loads((coll / "collection.json").read_text())["assets"]

    first = release("2026-01-01")
    check(first["g-routes"]["href"] == "https://b/transportation/g/routes.parquet"
          and first["g-routes"]["table:columns"][0]["name"] == "route_id", "GTFS table asset")
    second = release("2026-02-01")
    archived = {k: a["href"] for k, a in second.items() if "archive" in a["roles"]}
    check(archived == {
        "version-2026-01-01-g": "https://b/transportation/g/versions/2026-01-01/g.zip",
        "version-2026-01-01-stops": "https://b/transportation/g/versions/2026-01-01/stops.parquet",
        "version-2026-01-01-routes": "https://b/transportation/g/versions/2026-01-01/routes.parquet"},
        f"GTFS archives the whole release: {archived}")
    check(second["g"]["version"] == second["g-stops"]["version"] == "2026-02-01"
          and second["version-2026-01-01-stops"]["table:columns"], "GTFS current and archived columns")

if find_spec("duckdb"):
    # A reload that renumbers cartodb_id and objectid is not a change. An edit is.
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        def table(name, ids, block):
            path = tmp / f"{name}.parquet"
            pq.write_table(pa.table({"cartodb_id": ids, "OBJECTID": ids,
                                     "dc_key": ["k1", "k2"], "block": block}), path)
            return path
        first = table("a", [1, 2], ["x", "y"])
        reload = table("b", [7, 9], ["x", "y"])
        edited = table("c", [7, 9], ["x", "z"])
        h = extractor.content_hash
        check(h(first) == h(reload) and h(first).startswith(extractor.HASH_FORMAT),
              "renumbered ids hash the same")
        check(h(first) != h(edited), "an edited row changes the hash")
        legacy = h(first, legacy=True)
        check(extractor.same_rows(first, h(first), legacy)
              and not extractor.same_rows(reload, h(reload), legacy),
              "a pre-v2 hash compares with every column")

print("OK: refresh contract holds")
