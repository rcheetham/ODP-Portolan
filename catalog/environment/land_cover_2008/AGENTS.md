# AGENTS.md — Land Cover Raster (2008)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Philadelphia Land Cover Raster provides data on the types of surfaces in Philadelphia in 2008. Seven land cover classes were mapped: (1) tree canopy, (2) grass/shrub, (3) bare earth, (4) water, (5) buildings, (6) roads, and (7) other paved surfaces. Each pixel is one foot square.

## Accessing the data

The data is one Cloud Optimized GeoTIFF. GDAL, rasterio and QGIS read it over
HTTPS with range requests, so a reader fetches only the tiles it needs:

```python
import rasterio

with rasterio.open("https://data.source.coop/opendataphilly/odp-portolan/environment/land_cover_2008/land_cover_2008.tif") as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 64, r.width // 64))
```

The raster stays in the source's projection. `collection.json` names it in
`proj:code`.

## Classes

| Value | Class |
|---|---|
| `1` | Tree canopy |
| `2` | Grass/shrub |
| `3` | Bare earth |
| `4` | Water |
| `5` | Buildings |
| `6` | Roads |
| `7` | Other paved surfaces |

## Schema & field notes

The file is one band of 8-bit unsigned integers. The class values are in the
table under "Classes", quoted from the OpenDataPhilly description.

- Each pixel is 0.9999 feet square, in Pennsylvania South (ftUS),
  `EPSG:2272`.
- `255` is nodata. It fills the area outside the city.
- The COG has internal tiles of 512 by 512 pixels and overviews down to
  1/257 of the full size. Read an overview for a citywide summary.

## Data quality & usage notes

- The area of each class, measured from the 1/16 overview (pixels of about 16
  feet), in square miles:

  | Class | Square miles |
  |---|---|
  | `2` Grass/shrub | 33.3 |
  | `7` Other paved surfaces | 32.4 |
  | `1` Tree canopy | 26.6 |
  | `5` Buildings | 25.0 |
  | `6` Roads | 16.7 |
  | `4` Water | 8.4 |
  | `3` Bare earth | 0.6 |

  The classes add up to 143.0 square miles. An overview gives areas close to
  the full resolution, but not equal. Read the full resolution for small areas.
- The pixel at City Hall is `5` (Buildings).

## Example queries

The area of each class in a window, at full resolution. The window here is
about 2,000 feet square around City Hall:

```python
import numpy as np
import rasterio
from pyproj import Transformer

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/land_cover_2008/land_cover_2008.tif"
x, y = Transformer.from_crs(4326, 2272, always_xy=True).transform(-75.1636, 39.9526)
with rasterio.open(url) as r:
    window = rasterio.windows.from_bounds(x - 1000, y - 1000, x + 1000, y + 1000, r.transform)
    a = r.read(1, window=window)
    values, counts = np.unique(a[a != r.nodata], return_counts=True)
    sq_ft = abs(r.res[0] * r.res[1])
    print(dict(zip(values.tolist(), (counts * sq_ft).round().tolist())))
```

The citywide area of each class from an overview, in square miles:

```python
import numpy as np
import rasterio

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/land_cover_2008/land_cover_2008.tif"
with rasterio.open(url) as r:
    f = 16
    a = r.read(1, out_shape=(r.height // f, r.width // f))
    values, counts = np.unique(a[a != r.nodata], return_counts=True)
    sq_mi = (r.res[0] * f) * (r.res[1] * f) / 27878400
    print(dict(zip(values.tolist(), (counts * sq_mi).round(1).tolist())))
```

## Versions

`land_cover_2008.tif` is always the current file. Each earlier file stays at
`versions/<version>.tif` and never changes. `collection.json` lists every
version with its checksum. The catalog checks the source daily and records a
new version only when the file changed. See "Versions" in the [catalog guide](../../AGENTS.md).
