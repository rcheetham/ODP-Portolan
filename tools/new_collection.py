#!/usr/bin/env python3
"""Add ArcGIS collections to the catalog from a JSON spec.

For each entry in the spec, this writes:

- ``catalog/<topic>/<id>/collection.json``, ``README.md``, ``AGENTS.md`` and,
  for a layer, ``styles/default.json``
- a ``child`` link in the topic catalog, and the topic catalog itself (with a
  ``child`` link from the root) when the topic is new
- the rows of the collection tables in the topic ``README.md``/``AGENTS.md``
  and in ``catalog/AGENTS.md``
- the entry in ``tools/sources.json``

The first refresh then extracts the data, records the first version and draws
the thumbnail. After it, profile the data with ``tools/profile.py`` and write
the field notes, data quality notes and example queries into the new
``AGENTS.md``. Every claim there is quoted from a source or measured.

    python3 tools/new_collection.py spec.json [--dry-run]

A spec is a JSON list. Required keys per entry:

    id, topic, service, kind ("layer" or "table"), title, description,
    source_page, categories, update_frequency, min_days, question

and ``geometry`` ("polygon", "line" or "point") for a layer. Optional keys:

    org_url        another ArcGIS org's REST services URL
    layer          the FeatureServer layer number, when it is not 0
    server         "MapServer" for a layer of a MapServer, such as PASDA's. Default "FeatureServer"
    source         "carto" for a Carto table. ``service`` is then the
                   Carto table name. "file" for one GeoJSON, zipped shapefile,
                   CSV or XLSX file. ``service`` is then its URL. Default "arcgis".
    crs            for a zipped shapefile without a .prj, its CRS, such as "EPSG:2272". For a raster, the code of the
                   projection that the source gives without a code
    member         for a ZIP with several shapefiles, the file name of the one to read
    sheet          for an XLSX file, the sheet to read, when it is not the first
    jkan_match     for a file, a regex for its URL in the jkan record. The
                   newest match is the current release (tools/arcgis.py)
    edit_col       for a Carto table, a timestamp column whose newest value
                   shows new rows. Without it the table is due every min_days.
    mode           "yearly" for a large Carto table or ArcGIS table: one file per year of
                   ``date_col``, versioned year by year (docs/refresh.md)
    files          for a yearly file table or layer, one source file per period:
                   {"2025-2026": {"url": ..., "sheet": ..., "lacks": [...], "set": {...}}}.
                   ``service`` is then the newest URL. See ``download_year`` in tools/extract.py
                   A period with several source files lists them in "parts"
                   For a yearly raster, also "start" and "end", and any raster option below. "members" is a
                   pattern of the files to fetch from a ZIP, and "layer" is a raster in a geodatabase
    period         for yearly files, what one file covers. Default a school year:
                   {"noun": "fiscal quarter", "pattern": "<YYYY-QN>", "type": "string",
                   "description": ...}. ``type`` "int32" is for plain years
    columns        for a yearly file table, {column: DuckDB type}. Every year has these columns
    dates, money, point
                   for yearly files, how to read dates, amounts and coordinates.
                   See ``download_year`` in tools/extract.py
    nodata         for a raster of measurements, the value outside the data. Its overviews
                   then average the pixels. With ``classes``, the background value
    stream         for a zipped raster too large to unpack, the member to read in place
    cog_options    for a raster, options of the COG driver that replace the defaults
    overview_skip  for a raster of measurements, [codes] that no average may include
    value_note     for a raster of measurements, the AGENTS.md text on its values
    rename         for a yearly file table, {source column: column}
    processing     more sentences for the README Processing Notes
    example_year   for a yearly table, the year the AGENTS.md example reads (default 2025)
    geojson        true for a Carto table without geometry whose types the CSV
                   sample guesses wrong. gpio then reads GeoJSON (tools/extract.py)
    date_col       for a yearly table, the date column that sets the year (a
                   timestamp on Carto, a timestamp or "YYYY-MM-DD" text on ArcGIS)
    producer       {"name": ..., "url": ...}; default the City of Philadelphia
    license        {"href": ..., "title": ...}; default the City's terms of use
    license_note   one sentence for the README License section
    citation       the citation line; default built from producer and title
    color          the style colour
    topic_title, topic_lead, topic_category, topic_category_slug
                   required when the topic is new
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "catalog"
SOURCES = Path(__file__).resolve().parent / "sources.json"
BASE = "https://data.source.coop/opendataphilly/odp-portolan"
CITY = {"name": "City of Philadelphia", "url": "https://www.phila.gov/"}
CITY_TERMS = {"href": "https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/",
              "title": "City of Philadelphia terms of use"}
COLORS = {"polygon": "#4c78a8", "line": "#e45756", "point": "#2a9d8f"}
EXT = ["https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json",
       "https://stac-extensions.github.io/table/v1.2.0/schema.json",
       "https://stac-extensions.github.io/file/v2.1.0/schema.json"]
S3_PREFIX = "s3://opendataphilly/odp-portolan"
PARTITION_EXT = "https://schemas.portolan-sdi.org/incubating/partition/v1.0.0/schema.json"
STORAGE_EXT = "https://stac-extensions.github.io/storage/v2.0.0/schema.json"
# Clients list a partitioned collection through S3. Source Cooperative serves
# the bucket through an S3-compatible proxy, so name it (formats.md).
SCHEMES = {"sourcecoop": {"type": "custom-s3", "platform": "https://data.source.coop",
                          "bucket": "opendataphilly", "region": "us-west-2"}}
REQUIRED = ("id", "topic", "service", "kind", "title", "description", "source_page",
            "categories", "update_frequency", "min_days", "question")


def write(path: Path, text: str) -> None:
    """UTF-8 with LF endings on every platform, so CI reads what was written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def write_json(path: Path, doc: dict) -> None:
    write(path, json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def style(s: dict) -> dict:
    cid, geom = s["id"], s["geometry"]
    color = s.get("color", COLORS[geom])
    common = {"source": "data", "source-layer": cid}
    if geom == "polygon":
        layers = [{"id": f"{cid}-fill", "type": "fill", **common,
                   "paint": {"fill-color": color, "fill-opacity": 0.45}},
                  {"id": f"{cid}-line", "type": "line", **common,
                   "paint": {"line-color": "#023047", "line-width": 1}}]
    elif geom == "line":
        layers = [{"id": f"{cid}-line", "type": "line", **common,
                   "paint": {"line-color": color, "line-width": 1.5}}]
    else:
        layers = [{"id": f"{cid}-circle", "type": "circle", **common,
                   "paint": {"circle-color": color, "circle-radius": 4.5,
                             "circle-stroke-color": "#ffffff", "circle-stroke-width": 0.5}}]
    return {"version": 8, "name": "Simple Style",
            "sources": {"data": {"type": "vector", "url": f"pmtiles://../{cid}.pmtiles",
                                 "minzoom": 0, "maxzoom": 14}},
            "layers": layers}


SCHOOL_YEAR = {"noun": "school year", "pattern": "<YYYY-YYYY>", "type": "string",
               "description": "School year, such as `2025-2026`."}
FILE_KINDS = {".zip": "zipped shapefile", ".csv": "CSV file", ".xlsx": "Excel workbook"}
COG = "image/tiff; application=geotiff; profile=cloud-optimized"
RASTER_EXT = ["https://stac-extensions.github.io/projection/v2.0.0/schema.json",
              "https://stac-extensions.github.io/classification/v2.0.0/schema.json"]


def file_kind(url: str, kind: str = "") -> str:
    """What a file URL serves, from the extension of its path."""
    from urllib.parse import urlparse
    if kind == "raster":
        return "zipped raster" if url.lower().endswith(".zip") else "raster file"
    return FILE_KINDS.get(Path(urlparse(url).path).suffix.lower(), "GeoJSON file")


def layer_url(s: dict, default_org: str) -> str:
    if s.get("source") == "carto":
        return f"https://phl.carto.com/api/v2/sql?q=SELECT%20*%20FROM%20{s['service']}"
    if s.get("source") == "file":
        return s["service"]
    return f"{s.get('org_url', default_org)}/{s['service']}/{s.get('server', 'FeatureServer')}/{s.get('layer', 0)}"


def collection(s: dict, topic_title: str, default_org: str) -> dict:
    cid, folder = s["id"], f"{s['topic']}/{s['id']}"
    producer, lic = s.get("producer", CITY), s.get("license", CITY_TERMS)
    name = s["title"].split(" (")[0]
    links = [
        {"rel": "root", "href": "../../catalog.json", "type": "application/json", "title": "OpenDataPhilly in Portolan"},
        {"rel": "parent", "href": "../catalog.json", "type": "application/json", "title": topic_title},
        {"rel": "license", "href": lic["href"], "title": lic["title"]},
        {"rel": "agents", "href": "./AGENTS.md", "type": "text/markdown", "title": "Agent/LLM usage guide"},
        {"rel": "describedby", "href": "./README.md", "type": "text/markdown", "title": "Human-readable documentation"},
        {"rel": "via", "href": layer_url(s, default_org), "type": "text/html",
         "title": (f"Source Carto table: {s['service']}" if s.get("source") == "carto"
                   else f"Source {file_kind(s['service'], s['kind'])}" if s.get("source") == "file"
                   else f"Source ArcGIS {s['kind']}: {s['service']}")},
        {"rel": "via", "href": s["source_page"], "type": "text/html", "title": "Original source"},
    ]
    doc = {
        "type": "Collection", "id": cid, "stac_version": "1.1.0", "stac_extensions": list(EXT),
        "title": s["title"],
        "description": f"{s['description']}\n\nSource: [{name}]({s['source_page']}) on OpenDataPhilly.",
        "keywords": s["categories"], "license": "other",
        "providers": [{"name": producer["name"], "roles": ["producer", "licensor"], "url": producer["url"]},
                      {"name": "Source Cooperative", "roles": ["host"], "url": "https://source.coop/"}],
        # The first refresh replaces this placeholder with the data's own bbox.
        "extent": {"spatial": {"bbox": [[-75.2803, 39.8670, -74.9558, 40.1380]]},
                   "temporal": {"interval": [[None, None]]}},
        "links": links,
        "assets": {cid: {"href": f"{BASE}/{folder}/{cid}.parquet", "type": "application/vnd.apache.parquet",
                         "title": s["title"], "roles": ["data"]}},
    }
    if s.get("mode") == "yearly" and s["kind"] != "raster":
        glob = f"{S3_PREFIX}/{folder}/year=*/{cid}.parquet"
        del doc["assets"][cid]
        doc["stac_extensions"] += [PARTITION_EXT, STORAGE_EXT]
        kind = "GeoParquet" if s["kind"] == "layer" else "Parquet"
        period = s.get("period", SCHOOL_YEAR)
        per = period["noun"] if s.get("files") else f"year of `{s['date_col']}`"
        doc["description"] += (f"\n\nOne {kind} file per {per}. "
                               f"Read every year at once with the glob `{glob}`.")
        doc.update({"partition:scheme": "hive", "partition:strategy": "temporal",
                    "partition:keys": [{"name": "year", "type": period["type"], "description": period["description"]}]
                    if s.get("files") else [{"name": "year", "type": "int32",
                                        "description": f"Year of `{s['date_col']}`. Null for rows without one, or with one more than a month ahead."}],
                    "partition:glob": glob, "storage:schemes": SCHEMES})
    if s["kind"] == "layer":
        pm = f"{BASE}/{folder}/{cid}.pmtiles"
        doc["stac_extensions"].append("https://stac-extensions.github.io/web-map-links/v1.3.0/schema.json")
        links.append({"rel": "pmtiles", "href": pm, "type": "application/vnd.pmtiles", "pmtiles:layers": [cid]})
        doc["table:primary_geometry"] = "geometry"
        doc["pmtiles:layers"] = [cid]
        doc["assets"]["styles/default"] = {"href": "./styles/default.json", "type": "application/vnd.mapbox.style+json",
                                           "title": "Simple Style", "roles": ["style", "default"]}
        doc["assets"][f"{cid}-tiles"] = {"href": pm, "type": "application/vnd.pmtiles",
                                         "title": f"{cid} (vector tiles)", "roles": ["visual"]}
    if s.get("mode") == "gtfs":
        # The first refresh adds one data asset per table of the feed.
        doc["assets"][cid] = {"href": f"{BASE}/{folder}/{cid}.zip", "type": "application/zip",
                              "title": "GTFS feed zip as published", "roles": ["source"]}
        doc["description"] += ("\n\nA GTFS feed. Each file of the feed is one Parquet table at "
                               f"`{BASE}/{folder}/<table>.parquet`. A new release replaces every table at once.")
    if s["kind"] == "raster":
        doc["stac_extensions"] = [e for e in doc["stac_extensions"] if "/table/" not in e] + RASTER_EXT
        if not s.get("classes"):
            doc["stac_extensions"] = [e for e in doc["stac_extensions"] if "/classification/" not in e]
    if s["kind"] == "raster" and s.get("files"):
        # The first refresh adds one Item per year.
        del doc["assets"][cid]
        doc["item_assets"] = {"data": {"type": COG, "title": s["title"], "roles": ["data"], "nodata": s["nodata"]}}
        doc["description"] += (f"\n\nOne Cloud Optimized GeoTIFF per year, at `{BASE}/{folder}/year=<YYYY>/{cid}.tif`.")
    elif s["kind"] == "raster":
        doc["assets"][cid] = {"href": f"{BASE}/{folder}/{cid}.tif", "type": COG, "title": s["title"],
                              "roles": ["data"], **({"nodata": s["nodata"]} if "nodata" in s else {}),
                              **({"classification:classes": s["classes"]} if s.get("classes") else {})}
    doc["assets"]["documentation"] = {"href": "./README.md", "type": "text/markdown", "roles": ["documentation"]}
    return doc


def versions_md(s: dict) -> str:
    if s.get("mode") == "gtfs":
        return ("- `<table>.parquet` holds each file of the current release, and `" + s["id"] + ".zip` is the feed zip as published. "
                "`collection.json` names the release in `version`.\n"
                "- A new release replaces every table at once. The tables and the zip of each earlier release stay "
                "together at `versions/<version>/` and never change.")
    if s["kind"] == "raster" and s.get("files"):
        return (f"- `year=<YYYY>/{s['id']}.tif` holds one year, as a Cloud Optimized GeoTIFF.\n"
                "- The refresh reads a year again only when its source file changed. The outgoing "
                "file of that year stays at `versions/<YYYY>/<version>.tif` and never changes. "
                "The Item of the year lists every version with its dates and checksum.")
    if s["kind"] == "raster":
        return (f"- `{s['id']}.tif` is the current Cloud Optimized GeoTIFF. `collection.json` names its version in `version`.\n"
                "- Each earlier version stays at `versions/<version>.tif` and never changes. "
                "`collection.json` lists every version with its dates and checksum.")
    if s.get("mode") != "yearly":
        return (f"- `{s['id']}.parquet` is the current extract. `collection.json` names its version in `version`.\n"
                "- Each earlier version stays at `versions/<version>.parquet` and never changes. "
                "`collection.json` lists every version with its dates and checksum.")
    if s.get("files"):
        noun, pattern = (s.get("period", SCHOOL_YEAR)[k] for k in ("noun", "pattern"))
        last = noun.split()[-1]
        return (f"- `year={pattern}/{s['id']}.parquet` holds one {noun}.\n"
                f"- The refresh reads a {noun} again only when its source file changed. The outgoing "
                f"file of that {last} stays at `versions/{pattern}/<version>.parquet` and never changes. "
                f"`collection.json` lists every {last} and every version with its dates and checksum."
                + (f"\n- The vector tiles show the newest {last} only." if s["kind"] == "layer" else ""))
    return (f"- `year=<YYYY>/{s['id']}.parquet` holds the rows whose `{s['date_col']}` falls in that year. "
            f"Rows without a `{s['date_col']}`, or with one "
            f"more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.\n"
            "- The refresh extracts a year again only when it changed. The outgoing file of that year stays at "
            "`versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year "
            "and every version with its dates and checksum."
            + ("\n- The vector tiles show the newest year only." if s["kind"] == "layer" else ""))


def readme(s: dict) -> str:
    producer, lic = s.get("producer", CITY), s.get("license", CITY_TERMS)
    name = s["title"].split(" (")[0]
    note = s.get("license_note", f"{producer['name']} publishes this data under its [terms]({lic['href']}).")
    citation = s.get("citation", f"{producer['name']}. {s['title']}. Retrieved from [OpenDataPhilly]({s['source_page']}).")
    origin = (f"`{s['service']}` table on the City's Carto SQL API" if s.get("source") == "carto"
              else (f"newest GeoJSON release that the OpenDataPhilly record links. The first was {s['service']}"
                    if s.get("jkan_match") else f"{file_kind(s['service'])} at {s['service']}") if s.get("source") == "file"
              else f"{s['service']} ArcGIS {s.get('server', 'FeatureServer') if s['kind'] == 'layer' else 'table'}")
    if s.get("files"):
        origin = f"file that the publisher posts for each {s.get('period', SCHOOL_YEAR)['noun']}. The [source page]({s['source_page']}) links them"
    if s["kind"] == "raster":
        origin = (f"{file_kind(s['service'], 'raster')} that the publisher posts for each year. "
                  f"The [source page]({s['source_page']}) links them" if s.get("files")
                  else f"{file_kind(s['service'], 'raster')} at {s['service']}")
    steps = (" It writes a Cloud Optimized GeoTIFF with 512-pixel tiles, nearest-neighbour overviews, "
             "embedded statistics and a color table, in the source's own projection.") if s["kind"] == "raster" else (" It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, "
             "sorts the rows along a Hilbert curve, and builds vector tiles.") if s["kind"] == "layer" else ""
    if s["kind"] == "raster" and "nodata" in s and not s.get("classes"):
        steps = (" It writes a Cloud Optimized GeoTIFF with 512-pixel tiles and embedded statistics, in "
                 "the source's own projection. Each pixel keeps its value. An overview pixel is the "
                 "average of the pixels below it.")
    if s.get("mode") == "gtfs":
        origin = f"GTFS feed at {s['service']}" + (f", inner zip `{s['member']}`" if s.get("member") else "")
        steps = (" It writes each file of the feed to Parquet with every column and row. `stops` and `shapes` "
                 "become GeoParquet points in longitude and latitude (CRS84), sorted along a Hilbert curve. "
                 "Fields that the GTFS reference types as numbers become numbers when every value parses. "
                 "Every other field stays text, so IDs keep their leading zeros. The vector tiles draw one "
                 "line per `shape_id`.")
    if s.get("processing"):
        steps += " " + s["processing"]
    return f"""# {s['title']}

{s['description']}

Source: [{name}]({s['source_page']}) on OpenDataPhilly. OpenDataPhilly lists it under: {', '.join(s['categories'])}.

## Versions

{versions_md(s)}

{("`collection.json` lists the classes in `classification:classes`." if s.get("classes") else "`collection.json` links one STAC Item per year.") if s["kind"] == "raster" else "`collection.json` lists the columns of each table in the `table:columns` of its asset." if s.get("mode") == "gtfs" else "`collection.json` lists the columns in `table:columns`."} [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the {origin}.{steps}

## License

{note}

## Citation

{citation} Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
"""


def agents(s: dict) -> str:
    if s["kind"] == "raster":
        return agents_raster_years(s) if s.get("files") else agents_raster(s)
    if s.get("mode") == "gtfs":
        return agents_gtfs(s)
    if s.get("mode") == "yearly":
        return agents_yearly(s)
    url = f"{BASE}/{s['topic']}/{s['id']}/{s['id']}.parquet"
    if s["kind"] == "layer":
        load = "INSTALL spatial; LOAD spatial;\n"
        geo = ("Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads\n"
               "`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.")
    else:
        load, geo = "", "This is a table without geometry."
    return f"""# AGENTS.md — {s['title']}

Guidance for AI agents and LLMs working with this collection.

## Overview

{s['description']}

## Accessing the data

```sql
{load}INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  '{url}'
) LIMIT 5;
```

{geo}

## Versions

`{s['id']}.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is {s['update_frequency']} ([source]({s['source_page']})). The catalog
checks the source daily and records a new version at most every {s['min_days']} days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
"""


def agents_gtfs(s: dict) -> str:
    base = f"{BASE}/{s['topic']}/{s['id']}"
    return f"""# AGENTS.md — {s['title']}

Guidance for AI agents and LLMs working with this collection.

## Overview

{s['description']}

This is a [GTFS](https://gtfs.org/documentation/schedule/reference/) feed. Each file of
the feed is one table. `collection.json` lists the tables as the assets
`{s['id']}-<table>`, each with its row count and columns.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet('{base}/routes.parquet') LIMIT 5;
```

`stops` and `shapes` have a `geometry` column of points in longitude and latitude
(CRS84). They keep their latitude and longitude columns.

## Joins

The [GTFS reference](https://gtfs.org/documentation/schedule/reference/) defines these keys:

| From | To | Key |
|---|---|---|
| `routes` | `agency` | `agency_id` |
| `trips` | `routes` | `route_id` |
| `trips` | `calendar`, `calendar_dates` | `service_id` |
| `trips` | `shapes` | `shape_id` |
| `stop_times` | `trips` | `trip_id` |
| `stop_times` | `stops` | `stop_id` |
| `stops` | `stops` | `parent_station` to `stop_id` |

A join is valid only inside one release. Do not join a current table to an
archived one: the feed reuses and changes IDs from one release to the next.

## Versions

The current release is at `<table>.parquet`. Each earlier release stays, every table
and the feed zip together, at `versions/<version>/<table>.parquet` and never changes.
The catalog checks the feed daily and records a new version only when a file of
the feed changed. See "Versions" in the [catalog guide](../../AGENTS.md).
"""


def agents_raster(s: dict) -> str:
    url = f"{BASE}/{s['topic']}/{s['id']}/{s['id']}.tif"
    classes = "\n".join(f"| `{c['value']}` | {c['title']} |" for c in s.get("classes", []))
    return f"""# AGENTS.md — {s['title']}

Guidance for AI agents and LLMs working with this collection.

## Overview

{s['description']}

## Accessing the data

The data is one Cloud Optimized GeoTIFF. GDAL, rasterio and QGIS read it over
HTTPS with range requests, so a reader fetches only the tiles it needs:

```python
import rasterio

with rasterio.open("{url}") as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 64, r.width // 64))
```

The raster stays in the source's projection. `collection.json` names it in
`proj:code`.

## Classes

| Value | Class |
|---|---|
{classes}

## Versions

`{s['id']}.tif` is always the current file. Each earlier file stays at
`versions/<version>.tif` and never changes. `collection.json` lists every
version with its checksum. The catalog checks the source daily and records a
new version only when the file changed. See "Versions" in the [catalog guide](../../AGENTS.md).
"""


def agents_raster_years(s: dict) -> str:
    folder, cid = f"{s['topic']}/{s['id']}", s["id"]
    years = sorted(s["files"])
    return f"""# AGENTS.md — {s['title']}

Guidance for AI agents and LLMs working with this collection.

## Overview

{s['description']}

## Accessing the data

There is one Cloud Optimized GeoTIFF per year, at `year=<YYYY>/{cid}.tif`, for
{years[0]} to {years[-1]}. GDAL, rasterio and QGIS read it over HTTPS with range
requests, so a reader fetches only the tiles it needs:

```python
import rasterio

url = "{BASE}/{folder}/year={years[-1]}/{cid}.tif"
with rasterio.open(url) as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 16, r.width // 16), masked=True)
```

The rasters stay in the source's projection. Each year has a STAC Item beside
its file, at `year=<YYYY>/{cid}-<YYYY>.json`. The Item gives the dates of the
imagery, the outline of the data, and the projection in `proj:code`.

## Pixel values

{s['value_note']}

## Versions

Each year is versioned on its own. A refresh reads a year again only when its
source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.tif`. The Item of the year lists the current file as
the asset `data`, and each earlier file as an `archive` asset. The catalog
checks the source daily and records a new version at most every {s['min_days']} days.
See "Versions" in the [catalog guide](../../AGENTS.md).
"""


def agents_periods(s: dict) -> str:
    folder, cid = f"{s['topic']}/{s['id']}", s["id"]
    newest = max(s["files"])
    period, layer = s.get("period", SCHOOL_YEAR), s["kind"] == "layer"
    noun, pattern = period["noun"], period["pattern"]
    last = noun.split()[-1]
    spatial = "INSTALL spatial; LOAD spatial;\n" if layer else ""
    text = f"`year` is text, such as `{newest}`. It" if period["type"] == "string" else "`year`"
    shape = ("The vector tiles show the newest " + last + " only.\n\n"
             "Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads\n"
             "`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.") if layer \
        else "This is a table without geometry."
    return f"""# AGENTS.md — {s['title']}

Guidance for AI agents and LLMs working with this collection.

## Overview

{s['description']}

## Accessing the data

There is one {'GeoParquet' if layer else 'Parquet'} file per {noun}, at `year={pattern}/{cid}.parquet`.
Every file has the same columns. Read one {last} over HTTPS:

```sql
{spatial}INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  '{BASE}/{folder}/year={newest}/{cid}.parquet'
) LIMIT 5;
```

Read every {last} at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('{S3_PREFIX}/{folder}/year=*/{cid}.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

{text} comes from the directory name, not from a
column in the file. A filter on `year` reads only the files that it needs.
{shape}

## Versions

Each {noun} is versioned on its own. A refresh reads a {last} again only
when its source file changed, and keeps the outgoing file of that {last} at
`versions/{pattern}/<version>.parquet`. `collection.json` lists each {last} as an
asset named `{cid}-{pattern}`, and each earlier file as an `archive` asset.
The update frequency is {s['update_frequency']} ([source]({s['source_page']})). The catalog
checks the source daily and records a new version at most every {s['min_days']} days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
"""


def agents_yearly(s: dict) -> str:
    if s.get("files"):
        return agents_periods(s)
    folder, cid = f"{s['topic']}/{s['id']}", s["id"]
    layer = s["kind"] == "layer"
    kind = "GeoParquet" if layer else "Parquet"
    spatial = "INSTALL spatial; LOAD spatial;\n" if layer else ""
    crs = ("\nCoordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads\n"
           "`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.\n") if layer else ""
    return f"""# AGENTS.md — {s['title']}

Guidance for AI agents and LLMs working with this collection.

## Overview

{s['description']}

## Accessing the data

The rows are split into one {kind} file per year of `{s['date_col']}`, at
`year=<YYYY>/{cid}.parquet`. Read one year over HTTPS:

```sql
{spatial}INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  '{BASE}/{folder}/year={s.get('example_year', 2025)}/{cid}.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('{S3_PREFIX}/{folder}/year=*/{cid}.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `{s['date_col']}`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.
{crs}
## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `{cid}-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is {s['update_frequency']} ([source]({s['source_page']})). The catalog
checks the source daily and records a new version at most every {s['min_days']} days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
"""


def topic_tables(topic: str) -> None:
    """Rewrite the collection table in the topic README.md and AGENTS.md."""
    doc = read_json(CAT / topic / "catalog.json")
    rows = [f"| [{l['title']}]({l['href'].split('/')[1]}/README.md) | `{l['href'].split('/')[1]}` "
            f"| [AGENTS.md]({l['href'].split('/')[1]}/AGENTS.md) |"
            for l in doc["links"] if l["rel"] == "child"]
    table = "| Collection | Id | Agent guide |\n|---|---|---|\n" + "\n".join(rows) + "\n"
    for name in ("README.md", "AGENTS.md"):
        path = CAT / topic / name
        text = path.read_text(encoding="utf-8")
        start = text.index("| Collection | Id | Agent guide |")
        end = text.index("\n\n", start) + 1 if "\n\n" in text[start:] else len(text)
        write(path, text[:start] + table + text[end:])


def new_topic(s: dict) -> None:
    topic, title = s["topic"], s["topic_title"]
    cat, slug, lead = s["topic_category"], s["topic_category_slug"], s["topic_lead"]
    page = f"https://opendataphilly.org/categories/{slug}/"
    write_json(CAT / topic / "catalog.json", {
        "type": "Catalog", "stac_version": "1.1.0", "stac_extensions": [EXT[0]],
        "id": topic, "title": title,
        "description": f"{lead} Mirrored from [{cat}]({page}) on OpenDataPhilly. "
                       f"Read the [AGENTS.md]({BASE}/{topic}/AGENTS.md) agent guide before you query.",
        "links": [
            {"rel": "root", "href": "../catalog.json", "type": "application/json", "title": "OpenDataPhilly in Portolan"},
            {"rel": "parent", "href": "../catalog.json", "type": "application/json", "title": "OpenDataPhilly in Portolan"},
            {"rel": "describedby", "href": "./README.md", "type": "text/markdown", "title": f"{title} README"},
            {"rel": "agents", "href": "./AGENTS.md", "type": "text/markdown", "title": f"{title} agent guide"}]})
    table = "| Collection | Id | Agent guide |\n|---|---|---|\n"
    write(CAT / topic / "README.md",
          f"# {title}\n\n{lead} The datasets are listed under [{cat}]({page}) on OpenDataPhilly. "
          "Several also appear under other OpenDataPhilly categories, which each collection lists in its "
          f"`keywords`.\n\n{table}\nEach collection's README gives its source, license, and a query. "
          "The [catalog README](../README.md) covers the catalog as a whole.\n")
    write(CAT / topic / "AGENTS.md",
          f"# AGENTS.md — {title}\n\nThis subcatalog groups the collections below. Each collection's "
          "`AGENTS.md` gives its columns, join keys, quirks, and queries that were run against the "
          "published files. The [catalog guide](../AGENTS.md) covers joins across collections and the "
          f"version layout.\n\n{table}")
    root = read_json(CAT / "catalog.json")
    root["links"].append({"rel": "child", "href": f"./{topic}/catalog.json",
                          "type": "application/json", "title": title})
    write_json(CAT / "catalog.json", root)


def guide_row(s: dict) -> None:
    """Add the collection to the table in catalog/AGENTS.md."""
    path = CAT / "AGENTS.md"
    lines = path.read_text(encoding="utf-8").split("\n")
    start = lines.index("## Collections")
    last = max(i for i, line in enumerate(lines) if i > start and line.startswith("| `"))
    geom = {"polygon": "Polygon", "line": "Line", "point": "Point"}.get(s.get("geometry"), "Raster" if s["kind"] == "raster" else "None")
    lines.insert(last + 1, f"| `{s['id']}` | `{s['topic']}/{s['id']}` | {geom} | {s['question']} |")
    write(path, "\n".join(lines))


def check(spec: list[dict], sources: dict) -> None:
    for s in spec:
        missing = [k for k in REQUIRED if k not in s]
        if s.get("kind") == "layer" and s.get("geometry") not in COLORS:
            missing.append("geometry")
        if s.get("mode") == "gtfs" and (s.get("kind") != "layer" or s.get("geometry") != "line"):
            missing.append("kind layer and geometry line (a GTFS collection tiles its shapes)")
        by_file = s.get("mode") == "yearly" and s.get("source") == "file"
        if by_file:
            need = ("files", "nodata", "value_note") if s.get("kind") == "raster" else ("files", "columns", *(["point"] if s.get("geometry") == "point" else []))
            missing += [k for k in need if k not in s]
        if s.get("mode") == "yearly" and not by_file and not s.get("date_col"):
            missing.append("date_col (yearly needs a date_col)")
        if s.get("mode") == "yearly" and s.get("source") != "carto" and s.get("kind") != "table" \
                and not by_file:
            missing.append("kind table (an ArcGIS yearly collection must be a table)")
        if missing:
            sys.exit(f"{s.get('id', '?')}: missing {', '.join(missing)}")
        if s["id"] in sources["collections"]:
            sys.exit(f"{s['id']}: already in tools/sources.json")
        if not (CAT / s["topic"] / "catalog.json").exists():
            gaps = [k for k in ("topic_title", "topic_lead", "topic_category", "topic_category_slug") if k not in s]
            if gaps:
                sys.exit(f"{s['id']}: topic {s['topic']} is new and needs {', '.join(gaps)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("spec", type=Path)
    parser.add_argument("--dry-run", action="store_true", help="check the spec and stop")
    args = parser.parse_args()

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    sources = read_json(SOURCES)
    check(spec, sources)
    if args.dry_run:
        print(f"OK: {len(spec)} entries")
        return 0

    for s in spec:
        if not (CAT / s["topic"] / "catalog.json").exists():
            new_topic(s)
        topic = read_json(CAT / s["topic"] / "catalog.json")
        folder = CAT / s["topic"] / s["id"]
        write_json(folder / "collection.json", collection(s, topic["title"], sources["org_url"]))
        write(folder / "README.md", readme(s))
        write(folder / "AGENTS.md", agents(s))
        if s["kind"] == "layer":
            write_json(folder / "styles" / "default.json", style(s))
        topic["links"].append({"rel": "child", "href": f"./{s['id']}/collection.json",
                               "type": "application/json", "title": s["title"]})
        write_json(CAT / s["topic"] / "catalog.json", topic)
        topic_tables(s["topic"])
        guide_row(s)
        entry = {"service": s["service"], "kind": s["kind"], "update_frequency": s["update_frequency"],
                 "frequency_source": s["source_page"], "min_days": s["min_days"]}
        if "org_url" in s:
            entry["org_url"] = s["org_url"]
        if s.get("source") == "carto":
            entry.update(source="carto", table=entry.pop("service"))
        if s.get("source") == "file":
            url = entry.pop("service")
            entry.update(source="file", **({} if s.get("files") else {"url": url}))
        for key in ("edit_col", "mode", "date_col", "layer", "geojson", "jkan_match",
                    "crs", "member", "sheet", "envelope", "server", "classes", "thumbnail",
                    "files", "columns", "rename", "dates", "money", "point", "nodata", "overview_skip",
                    "stream", "cog_options"):
            if key in s:
                entry[key] = s[key]
        sources["collections"][s["id"]] = entry
        print(f"added {s['topic']}/{s['id']}")

    sources["collections"] = dict(sorted(sources["collections"].items()))
    write_json(SOURCES, sources)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
