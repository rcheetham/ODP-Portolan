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

## Versions

`land_cover_2008.tif` is always the current file. Each earlier file stays at
`versions/<version>.tif` and never changes. `collection.json` lists every
version with its checksum. The catalog checks the source daily and records a
new version only when the file changed. See "Versions" in the [catalog guide](../../AGENTS.md).
