#!/usr/bin/env python3
"""Write the catalog index, catalog/collections.parquet.

The catalog index is one GeoParquet file with one row for each catalog and
each collection. A client searches every collection with one query and reads
no collection.json. portolan-spec defines the layout in
specs/incubating/stac-geoparquet.md. The layout is experimental.

The file is generated in CI before tools/publish.py runs. It is never
committed, because .gitignore excludes *.parquet. The root catalog.json links
to it with rel "data" and the Parquet media type.

    python3 tools/catalog_index.py            # writes catalog/collections.parquet
    python3 tools/catalog_index.py --check    # also reads the file back
"""
from __future__ import annotations

import argparse
import json
import struct
import sys
from datetime import datetime
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
OUT = CATALOG / "collections.parquet"
MEDIA_TYPE = "application/vnd.apache.parquet"

_LINK = pa.struct([("href", pa.string()), ("rel", pa.string()),
                   ("type", pa.string()), ("title", pa.string())])
_PARENT = pa.struct([("id", pa.string()), ("href", pa.string())])
_BBOX = pa.struct([(k, pa.float64()) for k in ("xmin", "ymin", "xmax", "ymax")])
# The columns in the order of the specification table.
SCHEMA = pa.schema([
    ("type", pa.string()),
    ("id", pa.string()),
    ("href", pa.string()),
    ("links", pa.list_(_LINK)),
    ("parents", pa.list_(_PARENT)),
    ("geometry", pa.binary()),
    ("bbox", _BBOX),
    ("start_datetime", pa.timestamp("us", tz="UTC")),
    ("end_datetime", pa.timestamp("us", tz="UTC")),
    ("description", pa.string()),
    ("license", pa.string()),
    ("original", pa.string()),
    ("title", pa.string()),
    ("keywords", pa.list_(pa.string())),
])


def base_url(root: dict) -> str:
    """The public directory of the catalog, from the self link of the root."""
    self_href = next(l["href"] for l in root["links"] if l["rel"] == "self")
    return self_href.rsplit("/", 1)[0] + "/"


def polygon_wkb(xmin: float, ymin: float, xmax: float, ymax: float) -> bytes:
    """A counterclockwise bbox polygon as ISO WKB."""
    ring = [(xmin, ymin), (xmax, ymin), (xmax, ymax), (xmin, ymax), (xmin, ymin)]
    return struct.pack("<BIII", 1, 3, 1, len(ring)) + b"".join(
        struct.pack("<dd", x, y) for x, y in ring)


def instant(value: str | None) -> datetime | None:
    return None if value is None else datetime.fromisoformat(value.replace("Z", "+00:00"))


def row(doc: dict, path: Path, base: str, parents: list[dict]) -> dict:
    rel = path.relative_to(CATALOG).as_posix()
    is_collection = doc["type"] == "Collection"
    out = {
        "type": doc["type"],
        "id": doc["id"],
        "href": base + rel,
        "links": [{k: link.get(k) for k in ("href", "rel", "type", "title")}
                  for link in doc.get("links", [])],
        "parents": parents,
        "geometry": None, "bbox": None, "start_datetime": None, "end_datetime": None,
        "description": doc.get("description"),
        "license": doc.get("license") if is_collection else None,
        "original": json.dumps(doc, ensure_ascii=False, separators=(",", ":")),
        "title": doc.get("title"),
        "keywords": doc.get("keywords") if is_collection else None,
    }
    if is_collection:
        bbox = doc["extent"]["spatial"]["bbox"][0]
        half = len(bbox) // 2
        xmin, ymin, xmax, ymax = bbox[0], bbox[1], bbox[half], bbox[half + 1]
        # shortcut: no antimeridian split. Every collection here is in Pennsylvania.
        out["geometry"] = polygon_wkb(xmin, ymin, xmax, ymax)
        out["bbox"] = {"xmin": xmin, "ymin": ymin, "xmax": xmax, "ymax": ymax}
        start, end = doc["extent"]["temporal"]["interval"][0]
        out["start_datetime"], out["end_datetime"] = instant(start), instant(end)
    return out


def walk(path: Path, base: str, parents: list[dict], rows: list[dict]) -> None:
    """Add the row of one document and of every child it links to."""
    doc = json.loads(path.read_text(encoding="utf-8"))
    rows.append(row(doc, path, base, parents))
    me = parents + [{"id": doc["id"], "href": rows[-1]["href"]}]
    for link in doc.get("links", []):
        if link["rel"] == "child" and "://" not in link["href"]:
            walk((path.parent / link["href"]).resolve(), base, me, rows)


def _spread(v: int) -> int:
    v &= 0xFFFF
    v = (v | (v << 8)) & 0x00FF00FF
    v = (v | (v << 4)) & 0x0F0F0F0F
    v = (v | (v << 2)) & 0x33333333
    return (v | (v << 1)) & 0x55555555


def sort_key(r: dict) -> tuple:
    """Catalog rows first, then collections along a Z-order curve, as the spec asks."""
    b = r["bbox"]
    if b is None:
        return (0, 0, r["href"])
    x = int(((b["xmin"] + b["xmax"]) / 2 + 180) / 360 * 0xFFFF)
    y = int(((b["ymin"] + b["ymax"]) / 2 + 90) / 180 * 0xFFFF)
    return (1, _spread(x) | (_spread(y) << 1), r["href"])


def build() -> pa.Table:
    root_path = CATALOG / "catalog.json"
    base = base_url(json.loads(root_path.read_text(encoding="utf-8")))
    rows: list[dict] = []
    walk(root_path, base, [], rows)
    table = pa.Table.from_pylist(sorted(rows, key=sort_key), schema=SCHEMA)
    boxes = [r["bbox"] for r in rows if r["bbox"]]
    geo = {"version": "1.1.0", "primary_column": "geometry", "columns": {"geometry": {
        "encoding": "WKB", "geometry_types": ["Polygon"], "orientation": "counterclockwise",
        "bbox": [min(b["xmin"] for b in boxes), min(b["ymin"] for b in boxes),
                 max(b["xmax"] for b in boxes), max(b["ymax"] for b in boxes)],
        "covering": {"bbox": {k: ["bbox", k] for k in ("xmin", "ymin", "xmax", "ymax")}},
    }}}
    return table.replace_schema_metadata({b"geo": json.dumps(geo).encode()})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="read the file back")
    args = parser.parse_args()
    table = build()
    # One row group, as the spec asks: every row group would hold a collection
    # that covers the whole city, so smaller groups let no query skip one.
    pq.write_table(table, OUT, compression="zstd", row_group_size=max(table.num_rows, 1))
    n = {t: table.column("type").to_pylist().count(t) for t in ("Catalog", "Collection")}
    print(f"wrote {OUT.relative_to(ROOT)}: {n['Catalog']} catalogs, {n['Collection']} collections")
    if args.check:
        back = pq.read_table(OUT)
        on_disk = len(list(CATALOG.glob("**/collection.json")))
        assert back.schema.equals(SCHEMA, check_metadata=False)
        assert n["Collection"] == on_disk, f"{n['Collection']} rows, {on_disk} collection.json files"
        assert len(set(back.column("href").to_pylist())) == back.num_rows, "duplicate href"
        print("OK: the index has a row for every collection.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
