# AGENTS.md — Digital Elevation Model (DEM)

Guidance for AI agents and LLMs working with this collection.

## Overview

The elevation of the ground in Philadelphia, in feet, from LiDAR. There is one raster for each survey year: 2008, 2010, 2015, 2018, 2022 and 2025. The pixels are 3 to 5 feet square.

## Accessing the data

There is one Cloud Optimized GeoTIFF per year, at `year=<YYYY>/digital_elevation_model.tif`, for
2008 to 2025. GDAL, rasterio and QGIS read it over HTTPS with range
requests, so a reader fetches only the tiles it needs:

```python
import rasterio

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/digital_elevation_model/year=2025/digital_elevation_model.tif"
with rasterio.open(url) as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 16, r.width // 16), masked=True)
```

The rasters stay in the source's projection. Each year has a STAC Item beside
its file, at `year=<YYYY>/digital_elevation_model-<YYYY>.json`. The Item gives the dates of the
imagery, the outline of the data, and the projection in `proj:code`.

## Pixel values

The file is one band of 32-bit decimals. Each value is the elevation of the
ground in US survey feet. Empty pixels are `-32767`, and the file marks them as
nodata.

| Year | Pixel size | Projection |
|---|---|---|
| `2008` | 1 meter, or 3.2809 feet | `EPSG:2272` |
| `2010`, `2015` | 5 feet | `EPSG:2272` |
| `2018`, `2025` | 3 feet | `EPSG:2272` |
| `2022` | 3 feet | `EPSG:6565` |

- Both projections are the state plane of southern Pennsylvania in US survey feet.
  `EPSG:6565` is the same projection on the 2011 adjustment of NAD83.
- Each year has its own grid. The same row and column are not the same place in two years. Resample
  one year to the grid of the other before you subtract them.
- An overview pixel is the average of the pixels below it. Read the full resolution for a height at one place.

## Data quality & usage notes

- The heights of `2008` to `2022` are above the North American Vertical Datum of 1988 (NAVD88), by the source
  files or their metadata. The source of `2025` does not name a datum. Its heights agree with the other years.
- The LiDAR of `2022` was collected on March 29, 2022, by the surveyor's report. The LiDAR of the other years was
  collected in April. Their Items give the whole month as the date.
- Parts of the Delaware River and of other water are exactly `0` in `2008`. Later years have the height of the water
  surface there. The lowest places of `2008` are also higher than in the other years. Do not use `2008` for
  a change on water or in a deep pit.
- The rasters cover the city and a margin around it. The margin is not the same in every year.

## Example queries

The elevation at one point, near Valley Green in the Wissahickon Valley, in every year:

```python
import rasterio
from rasterio.warp import transform

base = "https://data.source.coop/opendataphilly/odp-portolan/environment/digital_elevation_model"
for year in (2008, 2010, 2015, 2018, 2022, 2025):
    with rasterio.open(f"{base}/year={year}/digital_elevation_model.tif") as r:
        xs, ys = transform("EPSG:4326", r.crs, [-75.2180], [40.0540])
        print(year, round(float(next(r.sample(zip(xs, ys)))[0]), 1))
```

The change in height from 2018 to 2025 in a box, on the grid of 2025:

```python
import numpy as np
import rasterio
from rasterio.vrt import WarpedVRT
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds

base = "https://data.source.coop/opendataphilly/odp-portolan/environment/digital_elevation_model"
with rasterio.open(f"{base}/year=2025/digital_elevation_model.tif") as new, \
        rasterio.open(f"{base}/year=2018/digital_elevation_model.tif") as old, \
        WarpedVRT(old, crs=new.crs, transform=new.transform, width=new.width, height=new.height,
                  resampling=rasterio.enums.Resampling.bilinear) as same_grid:
    box = transform_bounds("EPSG:4326", new.crs, -75.223, 40.043, -75.211, 40.056)
    window = from_bounds(*box, transform=new.transform).round_offsets().round_lengths()
    change = new.read(1, window=window, masked=True) - same_grid.read(1, window=window, masked=True)
    print("feet:", np.round(np.percentile(change.compressed(), [5, 50, 95]), 1))
```

## Versions

Each year is versioned on its own. A refresh reads a year again only when its
source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.tif`. The Item of the year lists the current file as
the asset `data`, and each earlier file as an `archive` asset. The catalog
checks the source daily and records a new version at most every 30 days.
See "Versions" in the [catalog guide](../../AGENTS.md).
