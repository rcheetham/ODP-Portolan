# Complete Streets

The Complete Streets Layer combines the Street Types developed by the City Planning Commission’s Pedestrian and Bicycle Plan, with the Complete Streets Handbook of the Mayor’s Office of Transportation and Utilities. It allows developers, planners, engineers and community groups to easily identify their street type and associated pedestrian, bicycle and other travel priorities to be included during the planning of new streets or large developments.

Source: [Complete Streets](https://opendataphilly.org/datasets/complete-streets/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Transportation.

## Versions

- `complete_streets.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CompleteStreetsTypesStndrds ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Complete Streets. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/complete-streets/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
