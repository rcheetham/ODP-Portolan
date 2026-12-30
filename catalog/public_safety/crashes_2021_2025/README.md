# Philadelphia Traffic Crashes (2021 to 2025)

This data set contains crash data for the years 2021 to 2025 from the Pennsylvania Department of Transportation (PennDOT). This is a subset of the annual Crash Data compiled and released by PennDOT for the entire state. This collection mirrors the `collision_crash_2021_2025` service of the dataset.

Source: [Philadelphia Traffic Crashes](https://opendataphilly.org/datasets/crashes/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation.

## Versions

- `crashes_2021_2025.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the collision_crash_2021_2025 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Traffic Crashes (2021 to 2025). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/crashes/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
