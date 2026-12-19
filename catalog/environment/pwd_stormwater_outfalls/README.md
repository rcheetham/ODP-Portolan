# Stormwater Outfalls

This point layer contains all the stormwater outfalls. The Purpose of this data is to describe the asset both locationally and via its attributes which are extensive for a GIS dataset and which are maintained.

Source: [Stormwater Outfalls](https://opendataphilly.org/datasets/pwd-stormwater-outfalls/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_stormwater_outfalls.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the OUTFALLS ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Stormwater Outfalls. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-stormwater-outfalls/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
