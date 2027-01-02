# AGENTS.md — LiDAR Point Cloud

Guidance for AI agents and LLMs working with this collection.

## Overview

LiDAR points of Philadelphia, as one Cloud Optimized Point Cloud (COPC) file per survey year. Each point has a position, a height in feet, and a class such as ground. The survey years are 2008, 2010, 2015, 2018, 2022 and 2025. They are added one at a time.

## Accessing the data

There is one file per year, at `year=<YYYY>/lidar_point_cloud.copc.laz`. Each file holds the full survey. The links
with `rel: "item"` in `collection.json` give the years that are available.

Do not download a file to read a part of it. COPC readers use range requests, so they fetch only the points they need.
This example reads a box of 500 feet near City Hall. It needs the packages `laspy`, `lazrs` and `requests`:

```python
import laspy
import numpy as np
from laspy.copc import Bounds, CopcReader

url = "https://data.source.coop/opendataphilly/odp-portolan/environment/lidar_point_cloud/year=2008/lidar_point_cloud.copc.laz"
with CopcReader.open(url) as survey:
    # Coordinates are state plane feet, EPSG:2272
    points = survey.query(Bounds(np.array([2693000, 235500]), np.array([2693500, 236000])))
ground = points[points.classification == 2]
print(len(points), "points,", len(ground), "on the ground")
print("median ground height:", round(float(np.median(ground.z)), 1), "feet")
```

Add `resolution=50` to `query` for a thinned copy, with about 50 feet between points. Then a box can cover the full city.

PDAL reads the same address with `readers.copc`. Its `bounds` and `resolution` options select points in the same way:

```bash
pdal translate --readers.copc.bounds="([2693000,2693500],[235500,236000])" \
  https://data.source.coop/opendataphilly/odp-portolan/environment/lidar_point_cloud/year=2008/lidar_point_cloud.copc.laz city_hall.laz
```

QGIS opens the address as a point cloud layer, with the protocol option for HTTP. Eptium shows the full survey in a web
browser. Give it the address after `?copc=`:
`https://viewer.copc.io/?copc=https://data.source.coop/opendataphilly/odp-portolan/environment/lidar_point_cloud/year=2008/lidar_point_cloud.copc.laz`

Each year has a STAC Item beside its file, at `year=<YYYY>/lidar_point_cloud-<YYYY>.json`. The Item gives the dates of
the survey, the outline of the points, the projection in `proj:code`, and the number of points in `pc:count`.

## The points

- `x` and `y` are state plane feet of southern Pennsylvania. `2008` to `2018` are in `EPSG:2272`. `2022` and `2025` are
  in `EPSG:6565`, the same projection on the 2011 adjustment of NAD83.
- `z` is the height in US survey feet above the North American Vertical Datum of 1988 (NAVD88).
- `classification` gives the class. Class `2` is ground.

### 2008

- Class `4` is above the ground. In Center City it includes the buildings. Class `1` is not classified and `7` is noise.
- Class `10` is not on the ground or on a building. These points are false returns far above the city.
  Leave them out.
- One square of about one mile has no points, near `40.022, -75.140`. The source does not have the file `Tile000103`.
- `gps_time` is the second of the GPS week, not a date. It is `0` for the points near City Hall.
- A few points have a damaged class. Use only the classes that are named here.

### 2010

- Class `1` is not classified. It holds the buildings and the trees. Class `7` is noise.
- Class `10` is a bridge deck or an elevated road, such as the deck of the Benjamin Franklin Bridge. In 2008 the same
  number means false returns.
- Class `13` is mostly false returns far above the city. Leave them out.
- `gps_time` is the second of the GPS week, not a date. The source does not name the days of the flights.
- One map tile has a few points in class `6`. Do not use this class to find buildings.

### 2015

- Class `1` is not classified and `7` is noise. No class stands for buildings or plants.
- Class `0` with the `overlap` flag is a point where two flight lines overlap. The source has these points in class `12`.
  They include ground, buildings and trees. For all points of a place, use them too. For an even density, leave them out.
- `gps_time` is a date. Add `1e9` to get the seconds since January 6, 1980. The flights were on April 18, 19, 22
  and 25, 2015, in UTC.
- A few points have a damaged class. Use only the classes that are named here.

### 2018

- Class `12` is the overlap of two flight lines. It includes ground, buildings, bridges and trees, and some tops of
  towers. The `overlap` flag is not set. For all points of a place, use this class too. For an even density, leave it out.
- Class `12` also has false returns far above and below the city. Filter on height.
- Class `6` is a building, `9` is water and `17` is a bridge deck. Classes `3`, `4` and `5` are plants, from low to high.
  Class `1` is not classified and `7` is noise.
- Class `10` is ground at the edge of water. In 2010 the same number means a bridge deck, and in 2008 a false return.
- `gps_time` is a date. Add `1e9` to get the seconds since January 6, 1980. The flights were on April 11, 13, 14, 19
  and 22, 2018, in UTC. One area near `40.053, -75.273` also has points of July 18, 2018.
- A small area near `40.140, -75.024` also has points of April 22, 2015, from the survey of that year.
- Near `39.962, -75.139` some points have no time. Their `gps_time` is not a number.

### 2025

- Eight map tiles of one half mile each are not complete. The files at the source end too early, so points at the end of
  each file are lost. The other tiles are complete. In the areas below, one part of the tile is empty or has fewer points,
  so do not use 2025 there to measure a change:

  | Source file | Center (latitude, longitude) | Points that are lost |
  |---|---|---|
  | `26822E227832N.las` | `39.934, -75.200` | Less than half |
  | `26848E238392N.las` | `39.963, -75.190` | About a third |
  | `26954E227832N.las` | `39.933, -75.153` | Few |
  | `27086E256872N.las` | `40.012, -75.103` | More than half |
  | `27086E259512N.las` | `40.019, -75.102` | About half |
  | `27086E262152N.las` | `40.026, -75.102` | About half |
  | `27086E264792N.las` | `40.033, -75.102` | More than half |
  | `27086E267432N.las` | `40.041, -75.101` | About half |

  The Item gives the number of lost points for each file in `odp:points_missing`.
- Class `6` is a building, `9` is water and `17` is a bridge deck. Classes `3`, `4` and `5` are plants, from low to high.
  Class `5` also has some points on buildings. Class `1` is not classified.
- Class `7` is noise. It also has many points on the tops of the tallest buildings in Center City. For the height of a
  tower, look at this class too.
- Class `20` is ground at the edge of water. A few points have class `0` or `18`, and four map
  tiles have points in class `8`. The source does not explain these classes.
- `gps_time` is a date. Add `1e9` to get the seconds since January 6, 1980. All flights were on April 18, 2025, in UTC.
  A few points have a damaged time.

## Data quality & usage notes

- Each file holds every point of the source, with all its values, except the points that are far outside the city or
  its heights. The Item lists each point that was left out in `odp:points_left_out`, as the source tile, `x`, `y` and `z`.
- Two years have gaps, because source files are missing or not complete. See 2008 and 2025 above.
- Noise is in the lower levels of the tree only. So a thinned copy has almost no noise, and the full detail has all of it.
- Some points are still far above or below the ground, and few of them are marked as noise. Filter on height.
- The dates in the Item of a year are the month of the survey when the source does not name the days.

## Versions

The scheduled refresh does not touch this collection. The surveys are finished, and each file was made once from the
LAS files of the City. See "Versions" in the [catalog guide](../../AGENTS.md).
