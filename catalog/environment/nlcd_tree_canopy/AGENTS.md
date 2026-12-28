# AGENTS.md — NLCD Tree Canopy Cover in Pennsylvania

Guidance for AI agents and LLMs working with this collection.

## Overview

Percent tree canopy cover for Pennsylvania from the National Land Cover Database (NLCD), one raster per year from 2011 to 2021 (version v2021-4). Each pixel is 30 meters square and holds the percent of its area under tree canopy. The USDA Forest Service produced the data, and PASDA clipped it to a rectangle around the state, so it also covers parts of the neighboring states.

## Accessing the data

There is one Cloud Optimized GeoTIFF per year, at `year=<YYYY>/nlcd_tree_canopy.tif`, for
2011 to 2021. GDAL, rasterio and QGIS read it over HTTPS with range
requests, so a reader fetches only the tiles it needs:

```python
import rasterio

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/nlcd_tree_canopy/year=2021/nlcd_tree_canopy.tif"
with rasterio.open(url) as r:
    print(r.crs, r.res, r.nodata)
    overview = r.read(1, out_shape=(r.height // 16, r.width // 16), masked=True)
```

The rasters stay in the source's projection. Each year has a STAC Item beside
its file, at `year=<YYYY>/nlcd_tree_canopy-<YYYY>.json`. The Item gives the dates of the
imagery, the outline of the data, and the projection in `proj:code`.

## Pixel values

The file is one band of 8-bit unsigned integers. The source metadata defines
the values: "Pixel values range from 0 to 100 percent. The non-processing area
is represented by value 254, and the background is represented by the value
255."

| Value | Meaning |
|---|---|
| `0` to `100` | Percent tree canopy cover |
| `254` | Non-processing area. Not a percent, so remove it before you compute |
| `255` | Background, such as Canada and the open sea. The file marks it as nodata |

- Every year has the same grid: `EPSG:5070` (NAD83 / Conus Albers), with
  30-meter pixels. A pixel has the same row and column in every year.
- `254` is on few pixels, and the number varies between years. A masked
  read hides `255` but not `254`.
- The raster is a rectangle, not the outline of Pennsylvania. Mask it with a
  boundary before you compute a value for the state.
- Water inside the United States is `0`, not `255`. A mean over a box that holds
  a lake or a wide river includes it.
- The overviews hold averages without `254` and `255`. Read an overview for a
  county or the state, and the full resolution for a small area.
- The statistics in the file header include `254`, so the maximum there is not
  a percent.

## Data quality & usage notes

- This is the NLCD version of the data, not the "Science" version. The source
  metadata says that it is "processed to remove small interannual changes". It
  defines a small change as one of less than 10 percent. A slow change can
  therefore appear in one year as a step.
- The producer also masked pixels "that are known to be 0 percent TCC, non-tree
  agriculture, and water". TCC is tree canopy cover.
- The metadata says that "All years are modeled separately". Its liability
  text says that changes "may or may not be depicted". Compare years over an
  area, not pixel by pixel.
- Each value is a modeled percent for the pixel. It is not a map of single trees.

## Example queries

Mean canopy percent in a box around Philadelphia, for the first and the last
year:

```python
import numpy as np
import rasterio
from rasterio.warp import transform_bounds

base = "https://data.source.coop/opendataphilly/odp-portolan/environment/nlcd_tree_canopy"
for year in (2011, 2021):
    with rasterio.open(f"{base}/year={year}/nlcd_tree_canopy.tif") as r:
        box = transform_bounds("EPSG:4326", r.crs, -75.28, 39.87, -74.96, 40.14)
        a = r.read(1, window=r.window(*box))
        print(year, round(float(a[a <= 100].mean()), 1))
```

The box includes land outside the city. For the city alone, mask the raster
with the [city limits](../../boundaries/city_limits/AGENTS.md).

Canopy percent at one point, in the Wissahickon Valley, in every year:

```python
import rasterio
from rasterio.warp import transform

base = "https://data.source.coop/opendataphilly/odp-portolan/environment/nlcd_tree_canopy"
for year in range(2011, 2022):
    with rasterio.open(f"{base}/year={year}/nlcd_tree_canopy.tif") as r:
        xs, ys = transform("EPSG:4326", r.crs, [-75.2140], [40.0500])
        print(year, next(r.sample(zip(xs, ys)))[0])
```

## Versions

Each year is versioned on its own. A refresh reads a year again only when its
source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.tif`. The Item of the year lists the current file as
the asset `data`, and each earlier file as an `archive` asset. The catalog
checks the source daily and records a new version at most every 30 days.
See "Versions" in the [catalog guide](../../AGENTS.md).
