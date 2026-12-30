#!/usr/bin/env python3
"""Render a framed 3:2 thumbnail for each layer collection that lacks one.

The method follows the portolan-thumbnails skill
(https://github.com/portolan-sdi/portolan-skills): chiitiler draws the
collection's default style over its PMTiles and a basemap, a probe render
without the basemap proves the frame holds data, and the asset gets its
``file:size`` and ``file:checksum``.

Framing:

- Strategy A, full extent, for polygons with few features or a boundary
  name. ``frame`` pads the bbox to 3:2.
- Strategy B, a zoomed 3:2 window over the densest grid cell of feature
  centres, for everything else. The zoom steps down until the window holds
  enough features.
- ``"thumbnail": {"center": [lon, lat], "zoom": z}`` in a collection's
  ``tools/sources.json`` entry overrides the choice, and so does
  ``"thumbnail": {"extent": true}``.

The refresh runs this after an extract, so a new collection has a thumbnail
before the conformance gate (PTL-VIZ-001) checks it. A person still has to look
at each new image: the probe catches an empty frame, not an ugly one.

Needs a chiitiler server (``npx chiitiler``, Node 24.22 or newer) on
``CHIITILER_URL``, default http://127.0.0.1:13579.

    python3 tools/thumbnails.py --list
    python3 tools/thumbnails.py                  # every layer without a thumbnail
    python3 tools/thumbnails.py --only bike_network --force
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from stac_versions import file_fields, newest_data, rel, write_json, years  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
SOURCES = Path(__file__).resolve().parent / "sources.json"

SIZE = 1024
QUALITY = 90
R = 6378137.0
EARTH_CIRC = 40075016.686
TARGET_ASPECT, MARGIN, MAX_CONTEXT = 1.5, 0.05, 2.5
BOUNDARY_WORDS = ("boundar", "border", "limit", "district", "ward", "division",
                  "precinct", "zone", "tract", "county", "city", "watershed",
                  "region", "block_group")
# The Portolan Positron style, drawn from the Protomaps OpenStreetMap PMTiles.
BASEMAP_STYLE = "https://tiles.portolan-sdi.org/basemaps/styles/portolan-positron.json"
BASEMAP_PMTILES = "https://data.source.coop/protomaps/openstreetmap/v4.pmtiles"
BASEMAP_MAXZOOM = 15
USER_AGENT = "odp-portolan-thumbnails (+https://github.com/rcheetham/ODP-Portolan)"


# --- Web Mercator framing, as in the skill's frame.py --------------------

def mx(lon): return math.radians(lon) * R
def inv_mx(x): return math.degrees(x / R)
def inv_my(y): return math.degrees(2 * math.atan(math.exp(y / R)) - math.pi / 2)


def my(lat):
    lat = max(min(lat, 85.05112878), -85.05112878)
    return R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def span_for_zoom(z, size_px=SIZE): return EARTH_CIRC * size_px / (256 * 2 ** z)


def frame(bbox):
    """Strategy A: pad a w,s,e,n bbox to 3:2. Returns (bbox, fill)."""
    w, s, e, n = bbox
    x0, x1, y0, y1 = mx(w), mx(e), my(s), my(n)
    for axis, (lo, hi) in (("x", (x0, x1)), ("y", (y0, y1))):
        if hi - lo < 1.0:  # a point or a line: floor the span at 1 km
            c = (lo + hi) / 2
            if axis == "x":
                x0, x1 = c - 500, c + 500
            else:
                y0, y1 = c - 500, c + 500
    dx, dy = (x1 - x0) * MARGIN, (y1 - y0) * MARGIN
    x0, x1, y0, y1 = x0 - dx, x1 + dx, y0 - dy, y1 + dy
    data_w, data_h = x1 - x0, y1 - y0
    if data_w / data_h < TARGET_ASPECT:
        pad = (min(data_h * TARGET_ASPECT, data_w * MAX_CONTEXT) - data_w) / 2
        x0, x1 = x0 - max(pad, 0), x1 + max(pad, 0)
    elif data_w / data_h > TARGET_ASPECT:
        pad = (min(data_w / TARGET_ASPECT, data_h * MAX_CONTEXT) - data_h) / 2
        y0, y1 = y0 - max(pad, 0), y1 + max(pad, 0)
    fill = min(data_w / (x1 - x0), data_h / (y1 - y0))
    return [inv_mx(x0), inv_my(y0), inv_mx(x1), inv_my(y1)], fill


def window(lon, lat, z):
    """Strategy B: a 3:2 window at zoom z centred on lon, lat."""
    span = span_for_zoom(z)
    cx, cy = mx(lon), my(lat)
    hw, hh = span / 2, span / (2 * TARGET_ASPECT)
    return [inv_mx(cx - hw), inv_my(cy - hh), inv_mx(cx + hw), inv_my(cy + hh)]


def strategy(collection: str, geometry: str, rows: int) -> str:
    """"A" for full extent, "B" for a zoomed window (the skill's defaults)."""
    if geometry == "polygon" and (rows <= 50 or any(w in collection for w in BOUNDARY_WORDS)):
        return "A"
    if rows >= 5000 or (geometry in ("point", "line") and rows >= 1000):
        return "B"
    return "A"


def dense_window(parquet: str, geometry: str) -> tuple[list[float], float, int]:
    """The window over the densest cell of feature centres, zooming out until full.

    The bbox covering column gives each centre, so no spatial extension is
    needed. Polygons and lines need 100 features in the window, points 200.
    """
    import duckdb

    need = 200 if geometry == "point" else 100
    con = duckdb.connect()
    if parquet.startswith("http"):
        con.execute("INSTALL httpfs; LOAD httpfs;")
    for z in (16, 15, 14, 13, 12):
        cell = span_for_zoom(z) / 111319.49
        n, lon, lat = con.execute(f"""
            WITH c AS (SELECT (bbox.xmin + bbox.xmax) / 2 AS x, (bbox.ymin + bbox.ymax) / 2 AS y
                       FROM read_parquet(?) WHERE bbox.xmin IS NOT NULL AND bbox.ymin IS NOT NULL),
            g AS (SELECT floor(x / {cell}) gx, floor(y / {cell}) gy, count(*) n FROM c GROUP BY 1, 2),
            top AS (SELECT gx, gy FROM g ORDER BY n DESC, gx, gy LIMIT 1)
            SELECT count(*), avg(x), avg(y) FROM c, top
            WHERE x BETWEEN (gx - 1) * {cell} AND (gx + 2) * {cell}
              AND y BETWEEN (gy - 1) * {cell} AND (gy + 2) * {cell}""", [parquet]).fetchone()
        if n >= need or z == 12:
            return window(lon, lat, z), z, n
    raise AssertionError("unreachable")


# --- Styles, as in the skill's buildstyle.py -----------------------------

def pmtiles_zooms(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        head = handle.read(127)
    if head[:7] != b"PMTiles":
        raise RuntimeError(f"{path} is not a PMTiles archive")
    return head[100], head[101]


def build_styles(style: dict, pmtiles: Path, basemap: dict | None) -> dict:
    """The render, probe and blank styles.

    The collection's symbol layers go, because its style names no glyphs.
    The basemap keeps its labels, because its style names its own glyphs.
    """
    minz, maxz = pmtiles_zooms(pmtiles)
    url = pmtiles.resolve().as_posix()

    def source(src=None):
        return {"type": (src or {}).get("type", "vector"),
                "tiles": [f"pmtiles://{url}/{{z}}/{{x}}/{{y}}"],
                "minzoom": minz, "maxzoom": maxz}

    layers = [l for l in style.get("layers", []) if l.get("type") != "symbol"]
    sources = {k: source(v) for k, v in style.get("sources", {}).items()} or {"data": source()}
    white = {"id": "background", "type": "background", "paint": {"background-color": "#ffffff"}}
    base = [white]
    render_sources = dict(sources)
    extra = {}
    if basemap:
        render_sources["basemap"] = {"type": "vector", "minzoom": 0, "maxzoom": BASEMAP_MAXZOOM,
                                     "tiles": [f"pmtiles://{BASEMAP_PMTILES}/{{z}}/{{x}}/{{y}}"]}
        base += [{**l, "id": f"basemap-{l['id']}", "source": "basemap"} if "source" in l
                 else {**l, "id": f"basemap-{l['id']}"} for l in basemap["layers"]]
        extra = {k: basemap[k] for k in ("glyphs", "sprite") if k in basemap}
    return {
        "render": {**style, **extra, "sources": render_sources, "layers": base + layers},
        "probe": {**style, "sources": sources, "layers": [white] + layers},
        "blank": {"version": 8, "sources": {}, "layers": [white]},
    }


def pick_basemap() -> dict | None:
    """The basemap style, or None to render on white when it cannot be read."""
    try:
        req = urllib.request.Request(BASEMAP_STYLE, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except (OSError, ValueError):
        return None


def clip(server: str, style: dict, bbox: list[float], size: int, ext: str, quality: int) -> bytes:
    query = urllib.parse.urlencode({"bbox": ",".join(f"{v:.6f}" for v in bbox),
                                    "size": size, "quality": quality})
    req = urllib.request.Request(f"{server}/clip.{ext}?{query}",
                                 data=json.dumps({"style": style}).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


# --- One collection ------------------------------------------------------

def geometry_of(style: dict) -> str:
    kinds = {l["type"] for l in style["layers"]}
    return "point" if "circle" in kinds else "polygon" if "fill" in kinds else "line"


def render(collection: str, entry: dict, staged: Path | None, server: str,
           basemap: str | None, workdir: Path) -> str:
    folder = rel(CATALOG, collection)
    coll_dir = CATALOG / folder
    doc = json.loads((coll_dir / "collection.json").read_text(encoding="utf-8"))
    style_key = next(k for k, a in doc["assets"].items() if {"style", "default"} <= set(a.get("roles", [])))
    style = json.loads((coll_dir / doc["assets"][style_key]["href"]).read_text(encoding="utf-8"))
    geometry = geometry_of(style)
    rows = doc.get("table:row_count", 0)

    local = staged / folder / f"{collection}.pmtiles" if staged else None
    if local is None or not local.exists():
        link = next(l for l in doc["links"] if l["rel"] == "pmtiles")
        local = workdir / f"{collection}.pmtiles"
        urllib.request.urlretrieve(link["href"], local)
    href = newest_data(doc, collection)["href"]
    parquet = staged / folder / href.split(f"/{folder}/", 1)[1] if staged else None
    parquet = str(parquet) if parquet and parquet.exists() else href

    override = entry.get("thumbnail", {})
    if "center" in override:
        bbox, how = window(*override["center"], override["zoom"]), f"B z{override['zoom']} (override)"
    elif override.get("extent") or strategy(collection, geometry, rows) == "A":
        bbox, fill = frame(doc["extent"]["spatial"]["bbox"][0])
        how = f"A fill {fill:.2f}"
    else:
        bbox, z, n = dense_window(parquet, geometry)
        how = f"B z{z}, {n} features in window"

    styles = build_styles(style, local, basemap)
    image = clip(server, styles["render"], bbox, SIZE, "jpg", QUALITY)
    probe = clip(server, styles["probe"], bbox, 256, "png", 100)
    blank = clip(server, styles["blank"], bbox, 256, "png", 100)
    if probe == blank:
        raise RuntimeError(f"{collection}: the frame holds no data ({how})")
    if len(probe) < len(blank) * 1.15:
        how += "; WARNING sparse frame"

    thumb = doc["assets"].get("thumbnail", {}).get("href", f"./{collection}.thumb.jpg")
    out = coll_dir / thumb
    out.write_bytes(image)
    doc["assets"]["thumbnail"] = {
        **doc["assets"].get("thumbnail", {}),
        "href": thumb, "type": "image/jpeg", "roles": ["thumbnail"],
        **file_fields(out),
    }
    doc["assets"]["thumbnail"].setdefault("title", f"{doc.get('title', collection)} thumbnail")
    write_json(coll_dir / "collection.json", doc)
    return how


def raster_asset(doc: dict, collection: str) -> dict:
    """The current COG asset, or the newest year's in a collection with one COG per year."""
    held = years(CATALOG, collection)
    return held[max(held)] if held else newest_data(doc, collection)


def shaded_relief(band, valid, cell: float):
    """Colors for elevations: a ramp from green to brown to white, shaded from the northwest."""
    import numpy as np

    low, high = np.percentile(band[valid], [1, 99])
    level = np.clip((band - low) / (high - low), 0, 1)
    stops = [0, 0.15, 0.4, 0.7, 1]
    ramp = [(84, 140, 104), (170, 196, 130), (226, 205, 150), (176, 130, 92), (245, 240, 235)]
    ground = np.where(valid, band, low)
    south, east = np.gradient(ground, cell)
    # 8 makes low hills visible at the scale of a city.
    slope, aspect = np.arctan(8 * np.hypot(south, east)), np.arctan2(south, -east)
    sun, zenith = np.radians(135), np.radians(45)
    shade = np.clip(np.cos(zenith) * np.cos(slope) + np.sin(zenith) * np.sin(slope) * np.cos(sun - aspect), 0, 1)
    rgb = np.stack([np.interp(level, stops, [c[i] for c in ramp]) for i in range(3)])
    rgb = np.clip(rgb * (0.45 + 0.75 * shade), 0, 254)
    return np.where(valid, rgb, 255).astype(np.uint8)


def render_raster(collection: str, staged: Path | None) -> str:
    """Draw a COG on white, over a 3:2 frame around the full raster.

    The colors come from its color table. A raster of decimals has none, and
    gets shaded relief.
    """
    import numpy as np
    import rasterio
    from rasterio.enums import Resampling
    from rasterio.windows import Window

    folder = rel(CATALOG, collection)
    coll_dir = CATALOG / folder
    doc = json.loads((coll_dir / "collection.json").read_text(encoding="utf-8"))
    href = raster_asset(doc, collection)["href"]
    local = staged / folder / href.split(f"/{folder}/", 1)[1] if staged else None
    src = str(local) if local and local.exists() else "/vsicurl/" + href
    height = round(SIZE / TARGET_ASPECT)
    with rasterio.open(src) as r:
        w = max(r.width, round(r.height * TARGET_ASPECT))
        h = round(w / TARGET_ASPECT)
        fill = r.nodata if r.nodata is not None else 0
        band = r.read(1, window=Window((r.width - w) // 2, (r.height - h) // 2, w, h),
                      out_shape=(height, SIZE), boundless=True, fill_value=fill,
                      resampling=Resampling.nearest)
        relief = r.dtypes[0].startswith("float")
        table = {} if relief else r.colormap(1)
        cell = r.res[0] * w / SIZE
    rgb = np.full((3, height, SIZE), 255, dtype=np.uint8)
    if relief:
        rgb = shaded_relief(band, band != fill, cell)
    for value, color in table.items():
        if value != fill and color[:3] != (0, 0, 0):  # black marks a code, not a class or measure
            rgb[:, band == value] = np.array(color[:3], dtype=np.uint8)[:, None]
    if (rgb == 255).all():
        raise RuntimeError(f"{collection}: the frame holds no classified pixels")
    out = coll_dir / f"{collection}.thumb.png"
    with rasterio.open(out, "w", driver="PNG", width=SIZE, height=height, count=3, dtype="uint8") as d:
        d.write(rgb)
    out.with_suffix(".png.aux.xml").unlink(missing_ok=True)
    doc["assets"]["thumbnail"] = {
        **doc["assets"].get("thumbnail", {}),
        "href": f"./{out.name}", "type": "image/png", "roles": ["thumbnail"],
        **file_fields(out),
    }
    doc["assets"]["thumbnail"].setdefault("title", f"{doc.get('title', collection)} thumbnail")
    write_json(coll_dir / "collection.json", doc)
    return f"A, full raster, {'shaded relief' if relief else 'color table'}"


def needs_thumbnail(collection: str) -> bool:
    coll_dir = CATALOG / rel(CATALOG, collection)
    doc = json.loads((coll_dir / "collection.json").read_text(encoding="utf-8"))
    asset = doc["assets"].get("thumbnail")
    has_tiles = any(l["rel"] == "pmtiles" for l in doc["links"]) or raster_asset(doc, collection).get("type", "").startswith("image/tiff")
    has_data = "version" in raster_asset(doc, collection)
    return has_tiles and has_data and (asset is None or not (coll_dir / asset["href"]).exists())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", help="comma-separated collection ids")
    parser.add_argument("--force", action="store_true", help="re-render existing thumbnails")
    parser.add_argument("--list", action="store_true", help="print the collections that need one")
    parser.add_argument("--staged", type=Path, default=os.environ.get("PUBLISH_DATA_DIR"),
                        help="staging directory with fresh PMTiles (default PUBLISH_DATA_DIR)")
    args = parser.parse_args()

    sources = json.loads(SOURCES.read_text())["collections"]
    names = [n.strip() for n in args.only.split(",")] if args.only else sorted(sources)
    todo = [n for n in names if sources[n]["kind"] in ("layer", "raster")
            and (args.force or needs_thumbnail(n))]
    if args.list:
        print("\n".join(todo))
        return 0
    if not todo:
        print("every layer collection has a thumbnail")
        return 0

    server = os.environ.get("CHIITILER_URL", "http://127.0.0.1:13579")
    basemap = pick_basemap()
    print(f"basemap: {BASEMAP_STYLE if basemap else 'none, rendering on white'}")
    failed = []
    with tempfile.TemporaryDirectory() as tmp:
        for name in todo:
            try:
                how = (render_raster(name, args.staged) if sources[name]["kind"] == "raster"
                       else render(name, sources[name], args.staged, server, basemap, Path(tmp)))
                print(f"{name:28} {how}", flush=True)
            except Exception as exc:  # noqa: BLE001 - report every collection
                failed.append(name)
                print(f"{name:28} FAILED: {exc}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
