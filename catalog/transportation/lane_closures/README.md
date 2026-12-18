# Street Lane Closures

Street lane closures for general public use. This is the master layer depicting the Lane Closures due to permitted road work.

Source: [Street Lane Closures](https://opendataphilly.org/datasets/street-lane-closures/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `lane_closures.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the LaneClosure_Master ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Street Lane Closures. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/street-lane-closures/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
