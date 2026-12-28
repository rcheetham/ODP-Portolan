# AGENTS.md — Pennsylvania High-Resolution Tree Canopy (2006-2008)

Guidance for AI agents and LLMs working with this collection.

## Overview

Tree canopy in Pennsylvania at a resolution of 1 meter, mapped to the scale of individual trees. The University of Vermont Spatial Analysis Laboratory mapped it from LiDAR of 2006 to 2008, together with later aerial imagery.

## Accessing the data

The data is one Cloud Optimized GeoTIFF. GDAL, rasterio and QGIS read it over
HTTPS with range requests, so a reader fetches only the tiles it needs:

```python
import rasterio

with rasterio.open("https://data.source.coop/opendataphilly/odp-portolan/environment/pa_tree_canopy_2006_2008/pa_tree_canopy_2006_2008.tif") as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 64, r.width // 64))
```

The raster stays in the source's projection. `collection.json` names it in
`proj:code`.

## Classes

| Value | Class |
|---|---|
| `0` | Other land cover, or outside Pennsylvania |
| `1` | Tree canopy |

## Pixel values

The file is one band of 8-bit unsigned integers, in `EPSG:5070` (NAD83 / Conus
Albers), with 1-meter pixels.

- The raster has no nodata value. `0` is both land without tree canopy and
  everything outside Pennsylvania. Mask the raster with a boundary before you
  compute a percent for an area at the state line.
- Do not read the full raster into memory. Read a window, or read an overview.
- An overview keeps one source pixel for each overview pixel. It does not
  average them. The mean of an overview is therefore an estimate of the share
  under canopy. Use the full resolution for a small area.

## Data quality & usage notes

- The canopy comes from two dates. The LiDAR is from 2006 to 2008, and the
  aerial imagery is later. The sources disagree on the year of the imagery. The
  metadata file inside the source ZIP gives 2013. The PASDA metadata page and
  OpenDataPhilly give 2010.
- The raster holds canopy, not a count of trees. The metadata file in the ZIP says that "single
  trees were not distinguished in contiguous canopy patches".
- The metadata names the main error: "The most common error was gaps in
  contiguous forest cover where LiDAR returns were relatively sparse".
- Do not subtract this raster from
  [NLCD Tree Canopy Cover](../nlcd_tree_canopy/AGENTS.md) to measure change.
  NLCD holds a modeled percent for 30-meter pixels, and this raster holds
  canopy or no canopy for 1-meter pixels.

## Example queries

The percent of a box in the Wissahickon Valley that is under tree canopy, at
full resolution:

```python
import rasterio
from rasterio.warp import transform

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/pa_tree_canopy_2006_2008/pa_tree_canopy_2006_2008.tif"
with rasterio.open(url) as r:
    (x,), (y,) = transform("EPSG:4326", r.crs, [-75.2140], [40.0500])
    a = r.read(1, window=r.window(x - 1000, y - 1000, x + 1000, y + 1000))
    print(round(float((a == 1).mean()) * 100, 1))
```

The same estimate for a larger box around Philadelphia, from an overview:

```python
import rasterio
from rasterio.warp import transform_bounds

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/pa_tree_canopy_2006_2008/pa_tree_canopy_2006_2008.tif"
with rasterio.open(url) as r:
    box = r.window(*transform_bounds("EPSG:4326", r.crs, -75.28, 39.87, -74.96, 40.14))
    a = r.read(1, window=box, out_shape=(int(box.height // 16), int(box.width // 16)))
    print(round(float((a == 1).mean()) * 100, 1))
```

The second box includes land in New Jersey, where every pixel is `0`. For the
city alone, mask the raster with the
[city limits](../../boundaries/city_limits/AGENTS.md).

## Versions

`pa_tree_canopy_2006_2008.tif` is always the current file. Each earlier file stays at
`versions/<version>.tif` and never changes. `collection.json` lists every
version with its checksum. The catalog checks the source daily and records a
new version only when the file changed. See "Versions" in the [catalog guide](../../AGENTS.md).
