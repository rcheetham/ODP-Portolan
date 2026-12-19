# Stormwater Management Practice Polygons

This layer represents Green Stormwater Infrastructure Stormwater Management Practice types. Integrating Green Stormwater Infrastructure (GSI) into a highly developed area such as Philadelphia requires a decentralized and creative approach to planning and design.

Source: [Stormwater Management Practice Polygons](https://opendataphilly.org/datasets/pwd-stormwater-management-practice-polygons/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_stormwater_practices.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GSI_SMP_TYPES ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Stormwater Management Practice Polygons. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-stormwater-management-practice-polygons/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
