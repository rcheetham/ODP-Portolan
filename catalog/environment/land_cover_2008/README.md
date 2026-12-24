# Land Cover Raster (2008)

The Philadelphia Land Cover Raster provides data on the types of surfaces in Philadelphia in 2008. Seven land cover classes were mapped: (1) tree canopy, (2) grass/shrub, (3) bare earth, (4) water, (5) buildings, (6) roads, and (7) other paved surfaces. Each pixel is one foot square.

Source: [Land Cover Raster](https://opendataphilly.org/datasets/philadelphia-land-cover-raster/) on OpenDataPhilly. OpenDataPhilly lists it under: Parks / Recreation, Planning / Zoning.

## Versions

- `land_cover_2008.tif` is the current Cloud Optimized GeoTIFF. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.tif` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the classes in `classification:classes`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped raster at https://www.pasda.psu.edu/download/philacity/data/PhiladelphiaLandCoverRaster2008.zip. It writes a Cloud Optimized GeoTIFF with 512-pixel tiles, nearest-neighbour overviews, embedded statistics and a color table, in the source's own projection.

## License

Philadelphia Parks and Recreation publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

Philadelphia Parks and Recreation. Land Cover Raster (2008). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-land-cover-raster/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
