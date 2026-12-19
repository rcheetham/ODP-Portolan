# Large Building Energy Benchmarking Data (not reported 2024)

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `properties_not_reported_2024` service of the dataset.

Source: [Large Building Energy Benchmarking Data](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Real Estate / Land Records.

## Versions

- `energy_benchmarking_not_reported_2024.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the properties_not_reported_2024 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Large Building Energy Benchmarking Data (not reported 2024). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
