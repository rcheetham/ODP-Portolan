# School Crossing Guards Locations

School crossing guard location data is used by Engineers and Public Safety to ensure the safety of children and other pedestrians when they cross streets around school zones.

Source: [School Crossing Guards Locations](https://opendataphilly.org/datasets/school-crossing-guard-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation, Education.

## Versions

- `school_crossing_guards.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the School_Crossing_Guards ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. School Crossing Guards Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/school-crossing-guard-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
