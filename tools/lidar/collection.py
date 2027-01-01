#!/usr/bin/env python3
"""Record finished COPC files in the LiDAR collection, and stage them for the upload.

The refresh never runs this. Run it on the PC, after merge.py:

    python tools/lidar/collection.py C:/sandbox/odp-lidar 2008

It writes one STAC Item per year and links ``merged.copc.laz`` into ``stage/``.
Upload the data before you publish the metadata. It needs laspy and lazrs.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import arcgis  # noqa: E402
import refresh  # noqa: E402
import stac_versions as stac  # noqa: E402

NAME = "lidar_point_cloud"
COPC = "application/vnd.laszip+copc"
EXT = ".copc.laz"
CELL = 256  # feet. The outline of the points follows squares of this size
EXTENSIONS = ["https://stac-extensions.github.io/file/v2.1.0/schema.json",
              "https://stac-extensions.github.io/projection/v2.0.0/schema.json",
              "https://stac-extensions.github.io/pointcloud/v2.0.0/schema.json", stac.VERSION_EXT]


def outline(path: Path, crs: str) -> tuple[dict, list[float]]:
    """The outline of the points, from the upper levels of the tree."""
    import laspy
    import numpy as np
    from rasterio.features import shapes
    from rasterio.transform import Affine
    from rasterio.warp import transform_geom
    from shapely.geometry import mapping, shape
    from shapely.ops import unary_union

    with laspy.CopcReader.open(path) as f:
        p = f.query(resolution=CELL / 4)
    good = ~np.isin(np.asarray(p.classification), (7, 18)) & (p.z > -100) & (p.z < 1300)
    x, y = np.floor(np.asarray(p.x)[good] / CELL).astype(int), np.floor(np.asarray(p.y)[good] / CELL).astype(int)
    grid = np.zeros((y.max() - y.min() + 1, x.max() - x.min() + 1), "u1")
    grid[y - y.min(), x - x.min()] = 1
    to_feet = Affine(CELL, 0, x.min() * CELL, 0, CELL, y.min() * CELL)
    parts = [shape(g) for g, _ in shapes(grid, mask=grid > 0, transform=to_feet)]
    joined = unary_union(parts).buffer(3 * CELL).buffer(-3 * CELL)  # water gives few points, so close the gaps
    parts = list(getattr(joined, "geoms", [joined]))
    most = max(g.area for g in parts)
    shape_ = unary_union([g for g in parts if g.area > most / 1000]).simplify(CELL)
    box = transform_geom(crs, "EPSG:4326", mapping(shape_.envelope), precision=7)["coordinates"][0]
    lon, lat = zip(*box)
    geometry = json.loads(json.dumps(transform_geom(crs, "EPSG:4326", mapping(shape_), precision=5)))
    return geometry, [min(lon), min(lat), max(lon), max(lat)]


def modified(url: str) -> datetime:
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "odp-portolan"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=60) as r:
                return parsedate_to_datetime(r.headers["Last-Modified"])
        except OSError:
            if attempt == 3:
                raise


def main() -> int:
    home, years = Path(sys.argv[1]), sorted(sys.argv[2:])
    sources = arcgis.load_sources()
    entry = sources["collections"][NAME]
    ctx = refresh.Context(refresh.load_config(), sources, datetime.now(timezone.utc))
    folder = stac.rel(ctx.catalog, NAME)
    parent = ctx.catalog / folder / "collection.json"
    for year in years:
        source = entry["files"][year]
        merged = home / "out" / f"year={year}" / "merged.copc.laz"
        facts = json.loads(merged.with_name("merged.json").read_text())
        tiles = [json.loads(p.read_text()) for p in sorted(merged.parent.glob("*.json")) if p.name != "merged.json"]
        tiles = [t for t in tiles if "digest" in t]
        if sum(t["points"] for t in tiles) != facts["points"] + len(facts["outside"]):
            raise SystemExit(f"{year}: the merged file does not have the points of its tiles")
        # Source files that end too early, with the number of points that are lost.
        short = [[t["source"].rsplit("/", 1)[1], t["missing"]] for t in tiles if t.get("missing")]
        doc = json.loads(parent.read_text(encoding="utf-8"))
        path = stac.item_path(ctx.catalog, NAME, year)
        if path.exists():
            raise SystemExit(f"{year} is already in the collection")
        with ThreadPoolExecutor(6) as pool:
            newest = max(pool.map(modified, [t["source"] for t in tiles]))
        updated = newest.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        geometry, bbox = outline(merged, source["crs"])
        title = f"{doc['title']}, {year}"
        item = {"type": "Feature", "stac_version": "1.1.0", "stac_extensions": EXTENSIONS,
                "id": f"{NAME}-{year}", "collection": NAME, "geometry": geometry, "bbox": bbox,
                "properties": {"title": title, "datetime": None, "start_datetime": source["start"],
                               "end_datetime": source["end"], "updated": ctx.stamp, "version": ctx.stamp[:10],
                               "pc:count": facts["points"], "pc:type": "lidar"},
                "assets": {"data": {
                    "href": stac.year_href(ctx.public_base, folder, year, EXT), "type": COPC, "title": title,
                    "roles": ["data"], "version": ctx.stamp[:10], "created": ctx.stamp,
                    "odp:source_updated": updated, "proj:code": source["crs"],
                    "odp:points_left_out": facts["outside"],
                    **({"odp:points_missing": short} if short else {}),
                    **stac.file_fields(merged)}},
                "links": [{"rel": "root", "href": "../../../catalog.json", "type": "application/json"},
                          {"rel": "parent", "href": "../collection.json", "type": "application/json"},
                          {"rel": "collection", "href": "../collection.json", "type": "application/json"},
                          {"rel": "via", "href": source["url"], "type": "text/html", "title": "Source LAS files"}]}
        path.parent.mkdir(parents=True, exist_ok=True)
        stac.write_json(path, item)
        staged = stac.year_path(home / "stage", folder, year, EXT)
        staged.parent.mkdir(parents=True, exist_ok=True)
        if not staged.exists():
            os.link(merged, staged)  # the same bytes, so no second copy on the disk

        items = stac.item_docs(ctx.catalog, NAME)
        boxes = [i["bbox"] for i in items.values()]
        doc["extent"] = {
            "spatial": {"bbox": [[*(min(b[i] for b in boxes) for i in (0, 1)),
                                  *(max(b[i] for b in boxes) for i in (2, 3))]]},
            "temporal": {"interval": [[min(i["properties"]["start_datetime"] for i in items.values()),
                                       max(i["properties"]["end_datetime"] for i in items.values())]]}}
        doc["links"] = [x for x in doc["links"] if x["rel"] != "item"] + [
            {"rel": "item", "href": f"./year={y}/{NAME}-{y}.json", "type": "application/geo+json",
             "title": i["properties"]["title"]} for y, i in items.items()]
        doc.update({"version": ctx.stamp[:10], "updated": ctx.stamp, "odp:source_updated": max(
                        i["assets"]["data"]["odp:source_updated"] for i in items.values()),
                    "odp:update_frequency": entry["update_frequency"],
                    "odp:update_frequency_source": entry["frequency_source"]})
        stac.write_json(parent, doc)
        print(f"{year}: {facts['points']:,} points, source of {updated}, bbox {bbox}")
    stac.stamp_catalog(ctx.catalog)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
