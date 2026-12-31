#!/usr/bin/env python3
"""Compare the OpenDataPhilly catalog with this mirror and write docs/coverage.md.

The script reads every ``_datasets/*.md`` record in the jkan repository
(opendataphilly/opendataphilly-jkan, branch main). It gives each dataset one
route, the first that applies:

- ``mirrored``: its page, ArcGIS service or Carto table is in tools/sources.json,
  or ``MERGED`` names the collections that hold it
- ``excluded``: the dataset, its publisher or its prefix is in ``EXCLUDED``,
  ``EXCLUDED_PUBLISHERS`` or ``EXCLUDED_PREFIXES``, with the reason. It has data, but we do not mirror it now
- ``arcgis``: a resource is an ArcGIS FeatureServer or MapServer layer, or an
  ArcGIS Hub download of one
- ``carto``: a resource is a phl.carto.com SQL query
- ``file``: a resource is a CSV, shapefile, GeoJSON, spreadsheet or other file
- ``raster``: a resource is imagery, a raster or a point cloud, by its format,
  by a name that says GRID, raster or imagery, or by an ArcGIS service on an
  imagery host, an ArcGIS tile cache or an ImageServer
- ``none``: only web pages, PDFs, feeds or live APIs

A dataset in ``OVERRIDE`` takes the route given there, before any other test.
To mirror an excluded dataset, delete its entry and add the collection.
A dataset in ``ALSO`` is listed under a second route too, but counted once.

``arcgis`` and ``carto`` collections need only a spec for
tools/new_collection.py. So does a ``file`` that is GeoJSON, a zipped
shapefile, CSV or XLSX. The refresh commit job runs this script after each
run that publishes.

    uv run --no-project --with pyyaml python tools/coverage.py
"""
from __future__ import annotations

import io
import json
import re
import sys
import tarfile
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "tools" / "sources.json"
OUT = ROOT / "docs" / "coverage.md"
JKAN = "https://codeload.github.com/opendataphilly/opendataphilly-jkan/tar.gz/refs/heads/main"
PAGE = "https://opendataphilly.org/datasets/{}/"

ARCGIS = re.compile(r"/rest/services/(?:[^/?]+/)*?([^/?]+)/(?:Feature|Map)Server", re.I)
# A Hub download link names the item and layer of a feature service, on any
# organisation's Hub, such as Chester County's.
HUB = re.compile(r"hub\.arcgis\.com/api/v3/datasets/([0-9a-f]{32}_\d+)", re.I)
CARTO = re.compile(r"phl\.carto\.com/.*?from\s+(\w+)", re.I)
FILES = {"CSV", "SHP", "GEOJSON", "ZIP", "XLSX", "XSLX", "XLS", "JSON", "GDB", "KML",
         "GEOPARQUET", "GTFS", "TXT"}
RASTERS = {"TIFF", "TIF", "JPEG", "JPG", "LAS", "ECW", "PNG", "PNG 24", "SID", "MRSID", "IMG", "GRID"}
# Some raster resources carry a container format (GDB, ZIP) and name the raster.
RASTER_NAME = re.compile(r"\b(?:GRID|raster|imagery)\b", re.I)
# Datasets routed by a decision, not by their resources: slug -> (route, reason).
OVERRIDE = {
    "philadelphia-basemaps": ("none", "map tile caches only; no data to mirror"),
    "septa-alerts": ("none", "live API; no data file to mirror"),
    "septa-bus-detours": ("none", "live API; no data file to mirror"),
    "septa-elevator-outages": ("none", "live API; no data file to mirror"),
    "septa-metro-apis": ("none", "live API; no data file to mirror"),
    "septa-regional-rail-trainview": ("none", "live API; no data file to mirror"),
    "septa-transitview": ("none", "live API; no data file to mirror"),
}
# Datasets whose files are earlier versions of other collections: slug -> collections.
# They are mirrored. Do not add a collection for one of these.
MERGED = {
    "historic-political-wards-divisions": ("political_wards", "political_divisions"),
    "historic-philadelphia-zoning": ("zoning_basedistricts", "zoning_overlays"),
}
# Datasets that hold data, but that we decided not to mirror now: slug -> reason.
# A mirrored dataset stays mirrored. Do not add a collection for one of these
# before its entry is gone.
_SDP = "Deferred. Each school year has several tables"
EXCLUDED = {
    "business-technical-support-resources": "Broken source. The Carto table fails and its data is missing",
    "parking-violations": "Broken source. The Carto table fails and its data is missing",
    "covid-cumulative-historical-snapshots": "No clear demand, and the publisher no longer updates it. It has "
                                             "more than 1,000 daily snapshots for each of 15 datasets",
    "fema-flood-hazard-zone-layer": "Broken source. The statewide PASDA layer returns an error, and "
                                    "the county ZIPs hold about 17 shapefiles each",
    "historic-maps": "No source files. The maps are tile services with export off, and no original scan "
                     "is available for download",
    "health-of-the-city": "Waits for a validator fix, https://github.com/portolan-sdi/rashid/issues/404",
    "sdp-district-employees": f"{_SDP}, such as employees and teacher attendance",
    "sdp-district-finances": f"{_SDP}, such as budget and expenditure",
    "sdp-philly-school-experience-survey": f"{_SDP}, one for each group that answers the survey",
    "sdp-pssa-keystone-performance": f"{_SDP}, by school and by district",
    "sdp-school-catchment-retention": f"{_SDP}: details, counts by school and counts by catchment",
    "sdp-school-meals-and-nutrition": "Deferred. The food security workbooks hold several data sheets each",
    "sdp-school-performance": f"{_SDP}, such as graduates, suspensions and screeners",
    "sdp-school-progress-report-data": "Deferred. The page holds two report series, SPR and SPREE, "
                                       "in different formats",
    "sdp-school-selection-information": f"{_SDP}: applications and applicant demographics",
    "sdp-youth-risk-behavior-survey": "Deferred. Each survey workbook holds two data sheets",
}
# Publishers whose datasets we decided not to mirror now: organization -> reason.
EXCLUDED_PUBLISHERS = {
    "Chester County GIS": "On hold until we contact the publisher about the mirror",
}
# The same, for each dataset whose slug starts with a prefix: prefix -> reason.
EXCLUDED_PREFIXES = {
    "montco-": "On hold until Montgomery County answers us about the mirror",
}
# Datasets that hold a second kind of data: slug -> (route, what). The dataset
# keeps its own route and is also listed under this one.
ALSO = {"aerial-photography": ("raster", "aerial imagery; the Tile_Index layers are its vector index")}
IMAGERY = re.compile(r"//imagery\.|//tiles\.arcgis\.com/|/ImageServer", re.I)
ROUTES = ("mirrored", "arcgis", "carto", "file", "raster", "excluded", "none")


def records(url: str = JKAN) -> list[dict]:
    """Every dataset record, with its slug, read from the repository tarball."""
    with urllib.request.urlopen(url, timeout=120) as response:
        archive = tarfile.open(fileobj=io.BytesIO(response.read()))
    found = []
    for member in archive.getmembers():
        if "/_datasets/" in member.name and member.name.endswith(".md"):
            text = archive.extractfile(member).read().decode("utf-8", "replace")
            front = yaml.safe_load(text.split("---", 2)[1]) or {}
            front["slug"] = member.name.rsplit("/", 1)[1][:-3]
            found.append(front)
    return found


def route(record: dict, pages: set, services: set, tables: set) -> tuple[str, str]:
    """The dataset's route and its detail (service, table or formats)."""
    if record["slug"] in OVERRIDE:
        return OVERRIDE[record["slug"]]
    if record["slug"] in MERGED:
        return "mirrored", ""
    resources = record.get("resources") or []
    urls = [str(r.get("url") or "") for r in resources]
    fmts = {str(r.get("format") or "").strip().upper() for r in resources}
    rasters = {f for r in resources
               if (f := str(r.get("format") or "").strip().upper()) in RASTERS
               or RASTER_NAME.search(str(r.get("name") or ""))}
    files = {str(r.get("format") or "").strip().upper() for r in resources
             if not RASTER_NAME.search(str(r.get("name") or ""))} & FILES
    # An imagery host, an ArcGIS tile cache or an ImageServer serves images, not features.
    imagery = [u for u in urls if IMAGERY.search(u)]
    if imagery:
        rasters.add("ArcGIS imagery service")
    arcgis = sorted({m.group(1) for u in urls if (m := ARCGIS.search(u)) and u not in imagery})
    hub = sorted({m.group(1) for u in urls if (m := HUB.search(u))})
    carto = sorted({m.group(1).lower() for u in urls
                    if (m := CARTO.search(urllib.parse.unquote_plus(u)))})
    if (PAGE.format(record["slug"]) in pages or services & set(arcgis)
            or tables & set(carto)):
        return "mirrored", ""
    reason = (EXCLUDED.get(record["slug"]) or EXCLUDED_PUBLISHERS.get(str(record.get("organization")).strip())
              or next((why for p, why in EXCLUDED_PREFIXES.items() if record["slug"].startswith(p)), None))
    if reason:
        return "excluded", reason
    if arcgis or hub:
        return "arcgis", ", ".join(arcgis or [f"Hub item {h}" for h in hub])
    if carto:
        return "carto", ", ".join(carto)
    if files:
        return "file", ", ".join(sorted(files))
    if rasters:
        return "raster", ", ".join(sorted(rasters))
    return "none", ", ".join(sorted(f for f in fmts if f)) or "no resources"


def cell(text: object) -> str:
    return str(text or "").replace("|", "/").replace("\n", " ").strip()


def main() -> int:
    collections = json.loads(SOURCES.read_text(encoding="utf-8"))["collections"]
    for slug, held_in in MERGED.items():
        if gone := set(held_in) - collections.keys():
            raise SystemExit(f"MERGED: {slug} names {sorted(gone)}, not in sources.json")
    pages = {c["frequency_source"] for c in collections.values()}
    services = {c["service"] for c in collections.values() if "service" in c}
    tables = {c["table"].lower() for c in collections.values() if "table" in c}

    rows = []
    for record in records():
        how, detail = route(record, pages, services, tables)
        categories = record.get("category") or ["Uncategorized"]
        rows.append({"slug": record["slug"], "title": cell(record.get("title")),
                     "org": cell(record.get("organization")), "route": how, "detail": cell(detail),
                     "category": cell(categories[0]),
                     "modified": cell(record.get("metadata_modified") or record.get("modified"))})

    totals = Counter(r["route"] for r in rows)
    by_category: dict[str, Counter] = defaultdict(Counter)
    for r in rows:
        by_category[r["category"]][r["route"]] += 1

    lines = [
        "# OpenDataPhilly coverage",
        "",
        "`tools/coverage.py` writes this file. It compares every dataset record in",
        "[opendataphilly-jkan](https://github.com/opendataphilly/opendataphilly-jkan)",
        "with `tools/sources.json`. Run it again to update it.",
        "",
        "Each dataset has one route, the first that applies:",
        "",
        "| Route | Meaning | Work to add it |",
        "|---|---|---|",
        "| mirrored | Its page, ArcGIS service or Carto table is in `sources.json`, or `MERGED` in `tools/coverage.py` names the collections that hold it as earlier versions | None |",
        "| excluded | It has data, but a decision holds it back | See the reason in [Excluded data](#excluded-data) |",
        "| arcgis | A resource is an ArcGIS FeatureServer or MapServer layer, or an ArcGIS Hub download of one | A spec for `new_collection.py`. A Hub item on another organisation's Hub also needs its `org_url` |",
        "| carto | A resource is a `phl.carto.com` query | A spec for `new_collection.py` |",
        "| file | A resource is a CSV, shapefile, GeoJSON, spreadsheet or other file | A spec with `source: file` for a GeoJSON, zipped shapefile, CSV or XLSX file. Other formats need a new extractor |",
        "| raster | A resource is imagery, a raster or a point cloud, by its format or its name | A COG or COPC pipeline |",
        "| none | Only web pages, PDFs, feeds or live APIs | Nothing to mirror |",
        "",
        "A dataset that `OVERRIDE` in `tools/coverage.py` names takes the route given there.",
        "The Source column then gives the reason. A dataset that `ALSO` names holds two kinds",
        "of data. It is listed under both routes, but the counts below count it once, under its",
        "own route. A dataset is counted under its first category.",
        "",
        "| Category | Datasets | " + " | ".join(ROUTES) + " |",
        "|---|---|" + "---|" * len(ROUTES),
    ]
    for category in sorted(by_category):
        counts = by_category[category]
        lines.append(f"| {category} | {sum(counts.values())} | "
                     + " | ".join(str(counts[r]) for r in ROUTES) + " |")
    lines.append(f"| **All** | **{len(rows)}** | "
                 + " | ".join(f"**{totals[r]}**" for r in ROUTES) + " |")

    listed = rows + [{**r, "route": ALSO[r["slug"]][0], "detail": cell(ALSO[r["slug"]][1])}
                     for r in rows if r["slug"] in ALSO]
    slugs = {r["slug"] for r in rows}
    for slug in sorted(EXCLUDED.keys() - slugs):
        print(f"warning: EXCLUDED names {slug}, which has no record", file=sys.stderr)
    for r in rows:
        if r["slug"] in EXCLUDED and r["route"] == "mirrored":
            print(f"warning: EXCLUDED names {r['slug']}, which is mirrored", file=sys.stderr)

    lines += ["", "## Excluded data", "",
              "These datasets have data, but the mirror does not hold them now. A decision excludes",
              "each one, for the reason given. `EXCLUDED`, `EXCLUDED_PUBLISHERS` and `EXCLUDED_PREFIXES`",
              "in `tools/coverage.py` hold the list. The `none` route is different. Its datasets have no",
              "data file or service to mirror.", "",
              "| Category | Dataset | Publisher | Reason | Record updated |", "|---|---|---|---|---|"]
    lines += [f"| {r['category']} | [{r['title']}]({PAGE.format(r['slug'])}) | {r['org']} "
              f"| {r['detail']} | {r['modified']} |"
              for r in sorted((r for r in rows if r["route"] == "excluded"),
                              key=lambda r: (r["org"], r["category"], r["title"].lower()))]
    for how in ROUTES[1:]:
        if how == "excluded":
            continue
        picked = sorted((r for r in listed if r["route"] == how),
                        key=lambda r: (r["category"], r["title"].lower()))
        if not picked:
            lines += ["", f"## Route: {how}", "", "No dataset has this route now."]
            continue
        lines += ["", f"## Route: {how}", "",
                  "| Category | Dataset | Publisher | Source | Record updated |", "|---|---|---|---|---|"]
        lines += [f"| {r['category']} | [{r['title']}]({PAGE.format(r['slug'])}) | {r['org']} "
                  f"| {r['detail']} | {r['modified']} |" for r in picked]

    OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} datasets, "
          + ", ".join(f"{r} {totals[r]}" for r in ROUTES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
