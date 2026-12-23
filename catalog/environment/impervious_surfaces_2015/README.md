# Impervious Surfaces (2015)

Impervious surfaces of Philadelphia, one of the City's planimetric layers drawn from aerial photography. This layer is the 2015 edition.

Source: [Impervious Surfaces](https://opendataphilly.org/datasets/impervious-surfaces/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Real Estate / Land Records.

## Versions

- `impervious_surfaces_2015.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://www.pasda.psu.edu/download/philacity/data/PhiladelphiaImperviousSurfaces2015.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Impervious Surfaces (2015). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/impervious-surfaces/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
