# AGENTS.md — Pennsylvania High-Resolution Land Cover (2013)

Guidance for AI agents and LLMs working with this collection.

## Overview

Land cover in Pennsylvania in 2013, in twelve classes at a resolution of 1 meter. The University of Vermont Spatial Analysis Laboratory mapped it from LiDAR of 2006 to 2008 and aerial imagery of 2005 to 2008 and 2013.

## Accessing the data

The data is one Cloud Optimized GeoTIFF. GDAL, rasterio and QGIS read it over
HTTPS with range requests, so a reader fetches only the tiles it needs:

```python
import rasterio

with rasterio.open("https://data.source.coop/opendataphilly/odp-portolan/environment/pa_land_cover_2013/pa_land_cover_2013.tif") as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 64, r.width // 64))
```

The raster stays in the source's projection. `collection.json` names it in
`proj:code`.

## Classes

| Value | Class |
|---|---|
| `1` | Water |
| `2` | Emergent wetlands |
| `3` | Tree canopy |
| `4` | Scrub/shrub |
| `5` | Low vegetation |
| `6` | Barren |
| `7` | Structures |
| `8` | Other impervious surfaces |
| `9` | Roads |
| `10` | Tree canopy over structures |
| `11` | Tree canopy over other impervious surfaces |
| `12` | Tree canopy over roads |

## Pixel values

The file is one band of 8-bit unsigned integers, in `EPSG:5070` (NAD83 / Conus
Albers), with 1-meter pixels. `0` is "Background" in the source metadata, and
the file marks it as nodata.

- Classes `10`, `11` and `12` are tree canopy above another surface. For all
  tree canopy, add `3`, `10`, `11` and `12`. For all impervious surfaces, add
  `7`, `8`, `9`, `10`, `11` and `12`.
- Do not read the full raster into memory. Read a window, or read an overview.
- An overview keeps one source pixel for each overview pixel. The share of a
  class in an overview is therefore an estimate. Use the full resolution for a
  small area.

## Data quality & usage notes

- The sources have different dates. The metadata lists "2006-2008 leaf-off LiDAR
  data, 2005-2008 leaf-off orthoimagery, and 2013 leaf-on orthoimagery". It dates
  the content to September 2013.
- The metadata says that "No accuracy assessment was performed for this layer".
  The accuracy that it gives is from earlier projects with the same method.
- [Pennsylvania High-Resolution Tree Canopy](../pa_tree_canopy_2006_2008/AGENTS.md)
  comes from the same laboratory and the same LiDAR. Do not subtract one from the
  other to measure change.
- [Delaware River Basin High-Resolution Land Cover](../drb_land_cover_2013/AGENTS.md)
  has the same classes for New Jersey, Delaware, Maryland and part of New York.
  Where the two overlap, do not add them together.

## Example queries

The percent of each class in a box around City Hall, at full resolution:

```python
import numpy as np
import rasterio
from rasterio.warp import transform

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/pa_land_cover_2013/pa_land_cover_2013.tif"
with rasterio.open(url) as r:
    (x,), (y,) = transform("EPSG:4326", r.crs, [-75.1636], [39.9526])
    a = r.read(1, window=r.window(x - 500, y - 500, x + 500, y + 500))
    values, counts = np.unique(a[a != r.nodata], return_counts=True)
    print(dict(zip(values.tolist(), (counts / counts.sum() * 100).round(1).tolist())))
```

The percent of the state under impervious surfaces, from an overview:

```python
import numpy as np
import rasterio

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/pa_land_cover_2013/pa_land_cover_2013.tif"
with rasterio.open(url) as r:
    a = r.read(1, out_shape=(r.height // 64, r.width // 64))
    land = a[a != r.nodata]
    print(round(float(np.isin(land, [7, 8, 9, 10, 11, 12]).mean()) * 100, 1))
```

## Versions

`pa_land_cover_2013.tif` is always the current file. Each earlier file stays at
`versions/<version>.tif` and never changes. `collection.json` lists every
version with its checksum. The catalog checks the source daily and records a
new version only when the file changed. See "Versions" in the [catalog guide](../../AGENTS.md).
