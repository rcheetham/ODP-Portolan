# Traffic Districts (boundary lines)

This layer was developed to aid the Traffic Division in planning, organizing, and maintaining traffic flow within the City of Philadelphia. Examples include: the maintenance and placing of stop signs and signals and monitoring street travel direction. This collection mirrors the `Traffic_Districts_arc` service of the dataset.

Source: [Traffic Districts](https://opendataphilly.org/datasets/traffic-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation, Boundaries.

## Versions

- `traffic_districts_arc.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Traffic_Districts_arc ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Traffic Districts (boundary lines). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/traffic-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
