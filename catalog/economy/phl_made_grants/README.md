# PHL Made Grant Program

The purpose of this grant program is to support and encourage the growth of manufacturing companies located in Philadelphia and to promote innovation in the industry. The program is open to all eligible manufacturing companies in the city.

Source: [PHL Made Grant Program](https://opendataphilly.org/datasets/phl-made-grant-program/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `phl_made_grants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the phl_made_grant_program ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PHL Made Grant Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/phl-made-grant-program/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
