#!/usr/bin/env python3
"""Record each extract as a version, in the Collection itself.

One copy of every extract exists in the bucket:

- ``<topic>/<coll>/<coll>.parquet`` is the current version. Its URL never
  changes. ``rel`` finds the ``<topic>/<coll>`` folder.
- ``<topic>/<coll>/versions/<version>.parquet`` holds each earlier version. A refresh
  archives the outgoing current file there before it replaces it, and the
  file never changes after that.

``collection.json`` describes all of them. The asset named after the
collection is the current version. Each earlier version is an asset named
``version-<version>`` with the role ``archive``. Every version asset carries:

- ``version``: the UTC date of the extract (``2026-10-06``, or
  ``2026-10-06-2`` for a forced second run that day)
- ``created``: when this catalog extracted the rows
- ``odp:source_updated``: the publisher's last edit time for the rows, or
  null when the source reports none
- ``table:row_count``, ``file:size``, ``file:checksum``
- ``odp:content_hash``: an order-independent hash of the rows, which the
  refresh uses to skip an extract that changed nothing

The Collection's ``version`` names the current version (STAC version
extension, PORTO-CORE-008).

A yearly collection (``"mode": "yearly"`` in ``tools/sources.json``) has
one file per year instead of one current file:

- ``<topic>/<coll>/year=<YYYY>/<coll>.parquet`` holds the rows of one year,
  as a Hive partition. Rows with no date go to
  ``year=__HIVE_DEFAULT_PARTITION__``, which DuckDB reads as a null year.
- Each year is an asset named ``<coll>-<YYYY>`` with its own version fields.
  A changed year archives its outgoing file at
  ``versions/<YYYY>/<version>.parquet``, as asset
  ``version-<YYYY>-<version>``.
- The Collection's row count is the sum over the years.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

VERSION_EXT = "https://stac-extensions.github.io/version/v1.2.0/schema.json"
PARQUET = "application/vnd.apache.parquet"
COG = "image/tiff; application=geotiff; profile=cloud-optimized"
ARCHIVE_PREFIX = "version-"
NULL_YEAR = "__HIVE_DEFAULT_PARTITION__"  # the Hive directory name for a null year
VERSION_FIELDS = ("version", "created", "odp:source_updated", "table:row_count", "proj:code", "proj:shape",
                  "odp:content_hash", "odp:repaired_geometries",
                  "odp:null_geometries", "odp:emptied_geometries", "odp:bbox", "file:size", "file:checksum")


def multihash(path: Path) -> str:
    """The sha2-256 multihash the file extension uses for file:checksum."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return "1220" + digest.hexdigest()


def file_fields(path: Path) -> dict:
    return {"file:size": path.stat().st_size, "file:checksum": multihash(path)}


def raster_facts(path: Path) -> dict:
    """The bbox in WGS84 and the projection of a COG. A raster has no rows or columns."""
    import rasterio
    from rasterio.warp import transform_bounds

    with rasterio.open(path) as r:
        bbox = [round(v, 10) for v in transform_bounds(r.crs, "EPSG:4326", *r.bounds)]
        return {"bbox": bbox, "proj:code": f"EPSG:{r.crs.to_epsg()}" if r.crs.to_epsg() else None,
                "proj:shape": [r.height, r.width],
                "nodata": int(r.nodata) if r.nodata is not None and r.nodata == int(r.nodata) else r.nodata}


def parquet_facts(path: Path) -> dict:
    """Row count, columns and (for GeoParquet) bbox."""
    import pyarrow.parquet as pq

    handle = pq.ParquetFile(path)
    schema = handle.schema_arrow
    facts = {
        "rows": handle.metadata.num_rows,
        "columns": [{"name": f.name, "type": str(f.type)} for f in schema],
        "bbox": None,
    }
    geo = (schema.metadata or {}).get(b"geo")
    if geo:
        column = json.loads(geo)["columns"]["geometry"]
        facts["bbox"] = [round(v, 10) for v in column.get("bbox", [])] or None
    return facts


def rel(catalog: Path, collection: str) -> str:
    """The collection's folder under the catalog, such as ``property/dor_parcel``.

    The bucket mirrors ``catalog/``, so this path is also the collection's
    prefix in the bucket and in the staging directory. The last part is the
    collection id.
    """
    found = list(catalog.glob(f"**/{collection}/collection.json"))
    if len(found) != 1:
        raise RuntimeError(f"{collection}: expected one collection.json, found {found}")
    return found[0].parent.relative_to(catalog).as_posix()


def current_href(public_base: str, folder: str, ext: str = ".parquet") -> str:
    return f"{public_base}/{folder}/{folder.rsplit('/', 1)[-1]}{ext}"


def year_href(public_base: str, folder: str, year: str, ext: str = ".parquet") -> str:
    return f"{public_base}/{folder}/year={year}/{folder.rsplit('/', 1)[-1]}{ext}"


def year_path(data_dir: Path, folder: str, year: str, ext: str = ".parquet") -> Path:
    return data_dir / folder / f"year={year}" / f"{folder.rsplit('/', 1)[-1]}{ext}"


def archive_href(public_base: str, folder: str, version: str, year: str | None = None,
                 ext: str = ".parquet") -> str:
    sub = f"{year}/" if year else ""
    return f"{public_base}/{folder}/versions/{sub}{version}{ext}"


def archive_path(data_dir: Path, folder: str, version: str, year: str | None = None,
                 ext: str = ".parquet") -> Path:
    """Where the staging directory holds an archived version for upload."""
    return data_dir / folder / "versions" / (year or "") / f"{version}{ext}"


def load(catalog: Path, collection: str) -> dict:
    return json.loads((catalog / rel(catalog, collection) / "collection.json").read_text())


def item_path(catalog: Path, collection: str, year: str) -> Path:
    """The STAC Item of one year of a raster collection, beside that year's COG."""
    return catalog / rel(catalog, collection) / f"year={year}" / f"{collection}-{year}.json"


def item_docs(catalog: Path, collection: str) -> dict[str, dict]:
    """The Item of each year of a raster collection, by year. Other collections have none."""
    folder = catalog / rel(catalog, collection)
    return {p.parent.name[len("year="):]: json.loads(p.read_text())
            for p in sorted(folder.glob(f"year=*/{collection}-*.json"))}


def current(catalog: Path, collection: str) -> dict | None:
    """The current version asset, or None before the first version."""
    asset = load(catalog, collection)["assets"].get(collection, {})
    return asset if "version" in asset else None


def years(catalog: Path, collection: str) -> dict[str, dict]:
    """The current asset of each year of a yearly collection, by year."""
    items = item_docs(catalog, collection)
    if items:
        return {year: doc["assets"]["data"] for year, doc in items.items()}
    return years_of(load(catalog, collection)["assets"], collection)


def newest_data(doc: dict, collection: str) -> dict:
    """The current data asset, or for a yearly collection the newest year's."""
    if collection in doc["assets"]:
        return doc["assets"][collection]
    prefix = f"{collection}-"
    dated = sorted(k for k, a in doc["assets"].items() if k.startswith(prefix)
                   and a.get("roles") == ["data"] and not k.endswith(NULL_YEAR))
    return doc["assets"][dated[-1]] if dated else {}


def versions(catalog: Path, collection: str) -> list[str]:
    """Every version, oldest first. Versions sort as dates.

    A yearly collection gives one version label to every year a run changed.
    """
    docs = [load(catalog, collection), *item_docs(catalog, collection).values()]
    return sorted({a["version"] for d in docs for a in d["assets"].values() if "version" in a})


def next_version(catalog: Path, collection: str, day: str) -> str:
    """``day``, or ``day-2``, ``day-3``... when a forced rerun repeats a day."""
    taken = set(versions(catalog, collection))
    label, n = day, 1
    while label in taken:
        n += 1
        label = f"{day}-{n}"
    return label


def add_version(
    *,
    catalog: Path,
    collection: str,
    version: str,
    parquet: Path,
    pmtiles: Path | None,
    public_base: str,
    source_updated: str | None,
    created: str,
    extra: dict,
    update_frequency: str,
    frequency_source: str,
    year: str | None = None,
    span: str | None = None,
) -> None:
    """Make ``parquet`` the current version and archive the one before.

    With ``year``, ``parquet`` is the new file of that year only.

    The outgoing current asset becomes ``version-<its version>`` at
    ``versions/<its version>.parquet``, with its size and checksum unchanged,
    so a reader can prove the archive holds the bytes that were current.
    """
    if year and parquet.suffix == ".tif":
        raise ValueError("a year of a raster collection is an Item. Use add_item_version")
    folder = rel(catalog, collection)
    path = catalog / folder / "collection.json"
    doc = json.loads(path.read_text())
    assets = doc["assets"]
    raster = parquet.suffix == ".tif"
    facts = raster_facts(parquet) if raster else parquet_facts(parquet)

    key = f"{collection}-{year}" if year else collection
    if key not in assets:
        assets[key] = {"type": COG if raster else PARQUET, "roles": ["data"]}
    old = assets[key]
    if year and (span or year == NULL_YEAR or "title" not in old):
        span = span or ("rows with no date or a date more than a month ahead"
                        if year == NULL_YEAR else year)
        old["title"] = f"{doc['title']}, {span}"
    if "version" in old:
        archive_asset(assets, key, public_base, folder, year, parquet.suffix)

    for key in VERSION_FIELDS:
        old.pop(key, None)
    old.update({
        "href": year_href(public_base, folder, year) if year else current_href(public_base, folder, parquet.suffix),
        "version": version,
        "created": created,
        "odp:source_updated": source_updated,
        **({k: facts[k] for k in ("proj:code", "proj:shape", "nodata")
            if facts.get(k) is not None} if raster
           else {"table:row_count": facts["rows"]}),
        **({"odp:bbox": facts["bbox"]} if year and facts["bbox"] else {}),
        **extra,
        **file_fields(parquet),
    })
    if pmtiles is not None and f"{collection}-tiles" in assets:
        assets[f"{collection}-tiles"].update(file_fields(pmtiles))

    if VERSION_EXT not in doc["stac_extensions"]:
        doc["stac_extensions"].append(VERSION_EXT)
    doc["version"] = version
    doc["updated"] = created
    doc["odp:source_updated"] = source_updated
    doc["odp:update_frequency"] = update_frequency
    doc["odp:update_frequency_source"] = frequency_source
    if raster:
        doc["extent"]["spatial"]["bbox"] = [facts["bbox"]]
        finish(doc)
        write_json(path, doc)
        return
    # Keep the column descriptions that tools/city_metadata.py wrote.
    described = {c["name"]: c["description"] for c in doc.get("table:columns", [])
                 if c.get("description")}
    doc["table:columns"] = [{**c, "description": described[c["name"]]}
                            if c["name"] in described else c for c in facts["columns"]]
    if year:
        year_totals(doc, collection)
    else:
        doc["table:row_count"] = facts["rows"]
        if "geoparquet:feature_count" in doc:
            doc["geoparquet:feature_count"] = facts["rows"]
        if facts["bbox"]:
            doc["extent"]["spatial"]["bbox"] = [facts["bbox"]]
    finish(doc)
    write_json(path, doc)


def footprint(path: Path) -> dict:
    """The outline of the valid pixels of a COG, in WGS84, from its smallest overview."""
    import rasterio
    from rasterio.features import shapes
    from rasterio.warp import transform_geom
    from shapely import unary_union
    from shapely.geometry import mapping, shape

    with rasterio.open(path) as r:
        levels = len(r.overviews(1))
    with rasterio.open(path, **({"OVERVIEW_LEVEL": levels - 1} if levels else {})) as r:
        valid = r.dataset_mask()
        parts = [shape(g) for g, v in shapes(valid, mask=valid > 0, transform=r.transform) if v]
        most = max(p.area for p in parts)  # leave out specks at the edge
        outline = unary_union([p for p in parts if p.area > most / 1000]).simplify(abs(r.res[0]))
        geometry = transform_geom(r.crs, "EPSG:4326", mapping(outline), precision=5)
    return json.loads(json.dumps(geometry))  # tuples become lists


def add_item_version(*, catalog: Path, collection: str, year: str, version: str, cog: Path,
                     public_base: str, source_updated: str | None, created: str, extra: dict,
                     source: dict, update_frequency: str, frequency_source: str) -> None:
    """Make ``cog`` the current file of one year of a raster collection.

    Portolan wants one Item per raster (PTL-COL-004). The Item holds the
    current file as ``data`` and each earlier file as an ``archive`` asset.
    ``source`` is the year's entry in sources.json, with the dates of the
    imagery.
    """
    folder = rel(catalog, collection)
    parent = catalog / folder / "collection.json"
    doc = json.loads(parent.read_text())
    path = item_path(catalog, collection, year)
    facts = raster_facts(cog)
    if path.exists():
        item = json.loads(path.read_text())
        archive_asset(item["assets"], "data", public_base, folder, year, ".tif")
    else:
        item = {"type": "Feature", "stac_version": "1.1.0", "stac_extensions": [
                    "https://stac-extensions.github.io/file/v2.1.0/schema.json",
                    "https://stac-extensions.github.io/projection/v2.0.0/schema.json", VERSION_EXT],
                "id": f"{collection}-{year}", "collection": doc["id"], "geometry": None, "bbox": None,
                "properties": {}, "assets": {}, "links": [
                    {"rel": "root", "href": "../../../catalog.json", "type": "application/json"},
                    {"rel": "parent", "href": "../collection.json", "type": "application/json"},
                    {"rel": "collection", "href": "../collection.json", "type": "application/json"}]}
    item["geometry"], item["bbox"] = footprint(cog), facts["bbox"]
    item["properties"] = {"title": f"{doc['title']}, {year}", "datetime": None,
                          "start_datetime": source["start"], "end_datetime": source["end"],
                          "updated": created, "version": version}
    item["assets"]["data"] = {
        "href": year_href(public_base, folder, year, ".tif"), "type": COG,
        "title": f"{doc['title']}, {year}", "roles": ["data"], "version": version,
        "created": created, "odp:source_updated": source_updated,
        **{k: facts[k] for k in ("proj:code", "proj:shape", "nodata") if facts.get(k) is not None},
        **extra, **file_fields(cog)}
    path.parent.mkdir(parents=True, exist_ok=True)
    write_json(path, item)

    items = item_docs(catalog, collection)
    if VERSION_EXT not in doc["stac_extensions"]:
        doc["stac_extensions"].append(VERSION_EXT)
    boxes = [i["bbox"] for i in items.values()]
    doc["extent"] = {
        "spatial": {"bbox": [[min(b[0] for b in boxes), min(b[1] for b in boxes),
                              max(b[2] for b in boxes), max(b[3] for b in boxes)]]},
        "temporal": {"interval": [[min(i["properties"]["start_datetime"] for i in items.values()),
                                   max(i["properties"]["end_datetime"] for i in items.values())]]}}
    doc["links"] = [l for l in doc["links"] if l["rel"] != "item"] + [
        {"rel": "item", "href": f"./year={y}/{collection}-{y}.json", "type": "application/geo+json",
         "title": i["properties"]["title"]} for y, i in items.items()]
    doc.update({"version": version, "updated": created, "odp:source_updated": source_updated,
                "odp:update_frequency": update_frequency,
                "odp:update_frequency_source": frequency_source})
    write_json(parent, doc)


def add_archive(*, catalog: Path, collection: str, version: str, parquet: Path,
                public_base: str, created: str, label: str, extra: dict) -> None:
    """Record an earlier edition as ``version-<version>``. The current version stays."""
    folder = rel(catalog, collection)
    path = catalog / folder / "collection.json"
    doc = json.loads(path.read_text())
    key = f"{ARCHIVE_PREFIX}{version}"
    if key in doc["assets"]:
        raise RuntimeError(f"{collection}: version {version} is already archived")
    if version >= doc["version"]:
        raise RuntimeError(f"{collection}: edition {version} is not older than "
                           f"the current version {doc['version']}")
    doc["assets"][key] = {
        "href": archive_href(public_base, folder, version), "type": PARQUET,
        "title": f"{doc['title']}, {label}", "roles": ["archive"],
        "version": version, "created": created, "odp:source_updated": None,
        "odp:edition": label, "table:row_count": parquet_facts(parquet)["rows"],
        **extra, **file_fields(parquet)}
    finish(doc)
    write_json(path, doc)


def gtfs_assets(assets: dict, collection: str) -> dict[str, dict]:
    """The current assets of a GTFS collection: the feed zip under its own
    name, and each table under ``<coll>-<table>``."""
    return {k: a for k, a in assets.items() if "version" in a and "archive" not in a.get("roles", [])
            and (k == collection or (k.startswith(f"{collection}-") and a.get("type") == PARQUET))}


def add_gtfs_version(*, catalog: Path, collection: str, version: str, feed: Path,
                     tables: dict[str, Path], pmtiles: Path | None, public_base: str,
                     source_updated: str | None, created: str, extra: dict,
                     update_frequency: str, frequency_source: str) -> None:
    """Make one GTFS release current, and archive the release before it whole.

    The outgoing zip and tables move to ``versions/<version>/``, each with
    its size, checksum and columns unchanged.
    """
    folder = rel(catalog, collection)
    path = catalog / folder / "collection.json"
    doc = json.loads(path.read_text())
    assets = doc["assets"]
    for key, old in gtfs_assets(assets, collection).items():
        name = Path(old["href"]).name
        assets[f"{ARCHIVE_PREFIX}{old['version']}-{Path(name).stem}"] = {
            "href": f"{public_base}/{folder}/versions/{old['version']}/{name}",
            "type": old["type"], "title": f"{name} of version {old['version']}", "roles": ["archive"],
            **{k: old[k] for k in (*VERSION_FIELDS, "table:columns", "odp:feed_version") if k in old},
        }
        del assets[key]
    common = {"version": version, "created": created, "odp:source_updated": source_updated}
    assets[collection] = {
        "href": f"{public_base}/{folder}/{collection}.zip", "type": "application/zip",
        "title": "GTFS feed zip as published", "roles": ["source"],
        **common, **extra, **file_fields(feed)}
    bbox = None
    for name, table in sorted(tables.items()):
        facts = parquet_facts(table)
        bbox = facts["bbox"] if name == "stops" else bbox
        assets[f"{collection}-{name}"] = {
            "href": f"{public_base}/{folder}/{name}.parquet", "type": PARQUET,
            "title": f"{name}.txt", "roles": ["data"], **common,
            "table:row_count": facts["rows"], "table:columns": facts["columns"], **file_fields(table)}
    if pmtiles is not None and f"{collection}-tiles" in assets:
        assets[f"{collection}-tiles"].update(file_fields(pmtiles))
    if VERSION_EXT not in doc["stac_extensions"]:
        doc["stac_extensions"].append(VERSION_EXT)
    doc.pop("table:columns", None)  # each table asset carries its own
    doc.update({"version": version, "updated": created, "odp:source_updated": source_updated,
                "odp:update_frequency": update_frequency,
                "odp:update_frequency_source": frequency_source})
    if bbox:
        doc["extent"]["spatial"]["bbox"] = [bbox]
    finish(doc)
    write_json(path, doc)


def archive_asset(assets: dict, key: str, public_base: str, folder: str,
                  year: str | None, ext: str = ".parquet") -> None:
    """Record the current asset ``key`` as an archive asset under versions/."""
    old = assets[key]
    archive = f"{year}-{old['version']}" if year else old["version"]
    assets[f"{ARCHIVE_PREFIX}{archive}"] = {
        "href": archive_href(public_base, folder, old["version"], year, ext),
        "type": old.get("type", PARQUET),
        "title": f"{key} as extracted on {old['version']}",
        "roles": ["archive"],
        **{k: old[k] for k in VERSION_FIELDS if k in old},
    }


def retire_year(*, catalog: Path, collection: str, year: str, public_base: str,
                created: str) -> str:
    """Archive the current file of a year the source no longer holds.

    The year's asset becomes an archive asset, and the current asset goes.
    Returns the bucket key of the current file, for upload_data.py to delete
    once the archive is in the bucket.
    """
    folder = rel(catalog, collection)
    path = catalog / folder / "collection.json"
    doc = json.loads(path.read_text())
    key = f"{collection}-{year}"
    archive_asset(doc["assets"], key, public_base, folder, year)
    del doc["assets"][key]
    doc["updated"] = created
    year_totals(doc, collection)
    finish(doc)
    write_json(path, doc)
    return f"{folder}/year={year}/{collection}.parquet"


def note_bbox(*, catalog: Path, collection: str, year: str, parquet: Path) -> None:
    """Record ``odp:bbox`` on a year whose rows did not change, and recompute the totals.

    A year recorded before ``odp:bbox`` existed has none, and the collection
    bbox cannot shrink until every year has one.
    """
    bbox = parquet_facts(parquet)["bbox"]
    if not bbox:
        return
    path = catalog / rel(catalog, collection) / "collection.json"
    doc = json.loads(path.read_text())
    doc["assets"][f"{collection}-{year}"]["odp:bbox"] = bbox
    year_totals(doc, collection)
    write_json(path, doc)


def note_hash(*, catalog: Path, collection: str, key: str, digest: str) -> None:
    """Record the current hash form on an unchanged version, with no new version."""
    path = catalog / rel(catalog, collection) / "collection.json"
    item = item_path(catalog, collection, key[len(collection) + 1:])
    if item.exists():
        path, key = item, "data"
    doc = json.loads(path.read_text())
    if doc["assets"][key].get("odp:content_hash") != digest:
        doc["assets"][key]["odp:content_hash"] = digest
        write_json(path, doc)


def year_totals(doc: dict, collection: str) -> None:
    """Row count, file count and bbox of a yearly collection, from its years."""
    held = years_of(doc["assets"], collection)
    rows = sum(a["table:row_count"] for a in held.values())
    doc["partition:file_count"] = len(held)
    # The union of the year bboxes. A year recorded before odp:bbox
    # existed keeps the old extent in the union until it is re-extracted.
    boxes = [a["odp:bbox"] for a in held.values() if a.get("odp:bbox")]
    if any("odp:bbox" not in a for a in held.values()) and doc.get("table:row_count"):
        boxes.append(doc["extent"]["spatial"]["bbox"][0])
    if boxes:
        doc["extent"]["spatial"]["bbox"] = [[min(b[0] for b in boxes), min(b[1] for b in boxes),
                                             max(b[2] for b in boxes), max(b[3] for b in boxes)]]
    doc["table:row_count"] = rows
    if "geoparquet:feature_count" in doc:
        doc["geoparquet:feature_count"] = rows


def finish(doc: dict) -> None:
    """The temporal extent from every version, and no stale item links."""
    times = [a.get("odp:source_updated") or a["created"] for a in doc["assets"].values()
             if "version" in a]
    doc["extent"]["temporal"]["interval"] = [[min(times), max(times)]]
    doc["links"] = [l for l in doc["links"]
                    if l["rel"] not in ("item", "latest-version")]


def years_of(assets: dict, collection: str) -> dict[str, dict]:
    prefix = f"{collection}-"
    return {k[len(prefix):]: a for k, a in assets.items()
            if k.startswith(prefix) and a.get("roles") == ["data"] and "version" in a}


def newest_update(catalog: Path) -> str | None:
    """The latest ``updated`` of any Collection under ``catalog``."""
    stamps = [json.loads(p.read_text()).get("updated")
              for p in catalog.glob("**/collection.json")]
    stamps = [s for s in stamps if s]
    return max(stamps) if stamps else None


def stamp_catalog(catalog: Path) -> None:
    """Set each Catalog's ``updated`` to the newest Collection's below it.

    A new version changes one Collection. Its topic Catalog and the root
    Catalog change too, because their children changed. A mirror Catalog
    needs ``updated`` (PTL-PRO-003). tests/test_no_stale_dates.py fails when
    the root and its newest Collection disagree.
    """
    for path in catalog.glob("**/catalog.json"):
        newest = newest_update(path.parent)
        doc = json.loads(path.read_text())
        if newest is None or doc.get("updated") == newest:
            continue
        doc["updated"] = newest
        write_json(path, doc)


def write_json(path: Path, doc: dict) -> None:
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
