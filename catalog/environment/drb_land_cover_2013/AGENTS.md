# AGENTS.md — Delaware River Basin High-Resolution Land Cover (2013)

Guidance for AI agents and LLMs working with this collection.

## Overview

Land cover in the Delaware River Basin and the counties around it, in twelve classes at a resolution of 1 meter. It covers Delaware, Maryland and the District of Columbia, and parts of New Jersey, New York and Pennsylvania. The University of Vermont Spatial Analysis Laboratory mapped it from LiDAR and aerial imagery.

## Accessing the data

The data is one Cloud Optimized GeoTIFF. GDAL, rasterio and QGIS read it over
HTTPS with range requests, so a reader fetches only the tiles it needs:

```python
import rasterio

with rasterio.open("https://data.source.coop/opendataphilly/odp-portolan/environment/drb_land_cover_2013/drb_land_cover_2013.tif") as r:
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

## Coverage

The raster is larger than the Delaware River Basin. It follows county lines:

- All of Delaware, Maryland and the District of Columbia.
- New Jersey, except most of the northeast. Bergen, Essex, Hudson, Middlesex,
  Passaic, Somerset and Union counties are all or almost all background.
- New York counties in and next to the basin: Broome, Greene, Orange, Schoharie,
  Sullivan and Ulster, and most of Chenango and Delaware.
- Pennsylvania, except the west.

Most of the open water of Delaware Bay is background, not class `1`. Do not use
the full raster as a total for the basin. Clip it to a basin boundary first.

## Pixel values

The file is one band of 8-bit unsigned integers, in `EPSG:5070` (NAD83 / Conus
Albers), with 1-meter pixels. `0` is background, and the file marks it as nodata.

- Classes `10`, `11` and `12` are tree canopy above another surface. For all
  tree canopy, add `3`, `10`, `11` and `12`. For all impervious surfaces, add
  `7`, `8`, `9`, `10`, `11` and `12`.
- Do not read the full raster into memory. Read a window, or read an overview.
- An overview keeps one source pixel for each overview pixel. The share of a
  class in an overview is therefore an estimate. Use the full resolution for a
  small area.

## Data quality & usage notes

- The sources disagree about the input dates. The metadata lists "2013 leaf-on
  orthoimagery, 2015 leaf-off orthoimagery, and leaf-off LiDAR acquired across a
  series of dates during the period 2006-2015". That text describes the New Jersey
  part. The OpenDataPhilly page lists older LiDAR and leaf-off imagery. Do not
  read every pixel as a measurement of 2013.
- The metadata says that "No accuracy assessment was performed for this layer".
- [Pennsylvania High-Resolution Land Cover](../pa_land_cover_2013/AGENTS.md) has
  the same classes and covers all of Pennsylvania. Where the two overlap, almost
  all sampled pixels have the same class. The two grids are offset by less than
  one pixel, so edges can differ. Use that collection for Pennsylvania alone. Use this one for an area that crosses the
  state line. Do not add the two together, and do not read a difference between
  them as change.

## Example queries

The percent of each class in a box around Rodney Square in Wilmington, at full
resolution:

```python
import numpy as np
import rasterio
from rasterio.warp import transform

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/drb_land_cover_2013/drb_land_cover_2013.tif"
with rasterio.open(url) as r:
    (x,), (y,) = transform("EPSG:4326", r.crs, [-75.5466], [39.7459])
    a = r.read(1, window=r.window(x - 500, y - 500, x + 500, y + 500))
    values, counts = np.unique(a[a != r.nodata], return_counts=True)
    print(dict(zip(values.tolist(), (counts / counts.sum() * 100).round(1).tolist())))
```

The percent of impervious surfaces in a box that crosses the Delaware River at
Trenton, from an overview:

```python
import numpy as np
import rasterio
from rasterio.warp import transform

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/drb_land_cover_2013/drb_land_cover_2013.tif"
with rasterio.open(url) as r:
    (x,), (y,) = transform("EPSG:4326", r.crs, [-74.7699], [40.2206])
    box = r.window(x - 10000, y - 10000, x + 10000, y + 10000)
    a = r.read(1, window=box, out_shape=(1250, 1250))
    land = a[a != r.nodata]
    print(round(float(np.isin(land, [7, 8, 9, 10, 11, 12]).mean()) * 100, 1))
```

## Versions

`drb_land_cover_2013.tif` is always the current file. Each earlier file stays at
`versions/<version>.tif` and never changes. `collection.json` lists every
version with its checksum. The catalog checks the source daily and records a
new version only when the file changed. See "Versions" in the [catalog guide](../../AGENTS.md).
