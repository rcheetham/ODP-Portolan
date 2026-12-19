# Green Stormwater Infrastructure Public Projects (streets)

Point and line geometric features representing planned and completed Green Stormwater Infrastructure (GSI). This collection mirrors the `GSI_Public_Projects_Street` service of the dataset.

Source: [Green Stormwater Infrastructure Public Projects](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_gsi_public_streets.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GSI_Public_Projects_Street ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Green Stormwater Infrastructure Public Projects (streets). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
