# Metrics for Philly Stat 360

Aggregated data used to populate cards and charts on the Philly Stat 360 dashbaord.

Source: [Metrics for Philly Stat 360](https://opendataphilly.org/datasets/phillystat360-metrics/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Health / Human Services, Public Safety, Real Estate / Land Records, Planning / Zoning, Environment.

## Versions

- `phillystat360_metrics.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the metrics ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Metrics for Philly Stat 360. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/phillystat360-metrics/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
