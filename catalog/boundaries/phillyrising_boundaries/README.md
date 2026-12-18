# PhillyRising Boundaries

The boundaries of the four designated pilot areas included in the Philly Rising program. Philly Rising focuses on areas with chronic quality of life concerns and works with residents and community groups to address neighborhood issues.

Source: [PhillyRising Boundaries](https://opendataphilly.org/datasets/philly-rising-boundaries/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Health / Human Services.

## Versions

- `phillyrising_boundaries.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PhillyRising_Boundaries ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PhillyRising Boundaries. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philly-rising-boundaries/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
