# Existing Trails

Contains an inventory of all know road bikeable trails in Philadelphia, as compiled for the 2013 Philadelphia Trail Master Plan. This feature class was used to create maps, graphics, and inform analysis as part of the Philadelphia Trail Master Plan, adopted by the Planning Commission in July 2013.

Source: [Existing Trails](https://opendataphilly.org/datasets/existing-trails/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation, Environment, Parks / Recreation.

## Versions

- `existing_trails.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Existing_Trails ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Existing Trails. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/existing-trails/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
