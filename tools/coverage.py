#!/usr/bin/env python3
"""Compare the OpenDataPhilly catalog with this mirror and write docs/coverage.md.

The script reads every ``_datasets/*.md`` record in the jkan repository
(opendataphilly/opendataphilly-jkan, branch main). It gives each dataset one
route, the first that applies:

- ``mirrored``: its page, ArcGIS service or Carto table is in tools/sources.json
- ``arcgis``: a resource is an ArcGIS FeatureServer or MapServer layer
- ``carto``: a resource is a phl.carto.com SQL query
- ``file``: a resource is a CSV, shapefile, GeoJSON, spreadsheet or other file
- ``raster``: a resource is imagery, a raster or a point cloud
- ``none``: only web pages, PDFs, feeds or live APIs

``arcgis`` and ``carto`` collections need only a spec for
tools/new_collection.py. ``file`` needs a new extractor.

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
CARTO = re.compile(r"phl\.carto\.com/.*?from\s+(\w+)", re.I)
FILES = {"CSV", "SHP", "GEOJSON", "ZIP", "XLSX", "XSLX", "XLS", "JSON", "GDB", "KML",
         "GEOPARQUET", "GTFS", "TXT"}
RASTERS = {"TIFF", "TIF", "JPEG", "JPG", "LAS", "ECW", "PNG", "PNG 24", "SID", "MRSID"}
ROUTES = ("mirrored", "arcgis", "carto", "file", "raster", "none")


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
    resources = record.get("resources") or []
    urls = [str(r.get("url") or "") for r in resources]
    fmts = {str(r.get("format") or "").strip().upper() for r in resources}
    arcgis = sorted({m.group(1) for u in urls if (m := ARCGIS.search(u))})
    carto = sorted({m.group(1).lower() for u in urls
                    if (m := CARTO.search(urllib.parse.unquote_plus(u)))})
    if (PAGE.format(record["slug"]) in pages or services & set(arcgis)
            or tables & set(carto)):
        return "mirrored", ""
    if arcgis:
        return "arcgis", ", ".join(arcgis)
    if carto:
        return "carto", ", ".join(carto)
    if fmts & FILES:
        return "file", ", ".join(sorted(fmts & FILES))
    if fmts & RASTERS:
        return "raster", ", ".join(sorted(fmts & RASTERS))
    return "none", ", ".join(sorted(f for f in fmts if f)) or "no resources"


def cell(text: object) -> str:
    return str(text or "").replace("|", "/").replace("\n", " ").strip()


def main() -> int:
    collections = json.loads(SOURCES.read_text(encoding="utf-8"))["collections"]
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
        "| mirrored | Its page, ArcGIS service or Carto table is in `sources.json` | None |",
        "| arcgis | A resource is an ArcGIS FeatureServer or MapServer layer | A spec for `new_collection.py` |",
        "| carto | A resource is a `phl.carto.com` query | A spec for `new_collection.py` |",
        "| file | A resource is a CSV, shapefile, GeoJSON, spreadsheet or other file | A new extractor |",
        "| raster | A resource is imagery, a raster or a point cloud | A COG or COPC pipeline |",
        "| none | Only web pages, PDFs, feeds or live APIs | Nothing to mirror |",
        "",
        "A dataset is counted under its first category.",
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

    for how in ROUTES[1:]:
        picked = sorted((r for r in rows if r["route"] == how),
                        key=lambda r: (r["category"], r["title"].lower()))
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
