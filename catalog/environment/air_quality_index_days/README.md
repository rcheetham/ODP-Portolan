# Air Quality Index Days

Number of bad AQI (air quality index) days, dating back to 1990.

Source: [Air Quality Index Days](https://opendataphilly.org/datasets/air-quality-index-days/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services.

## Versions

- `air_quality_index_days.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `air_quality_index_days` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Air Quality Index Days. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/air-quality-index-days/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
