# COVID Hospitalizations

The City's COVID datasets are a snapshot in time from 2020 to December 2024. This table breaks down the hospitalizations within the city limits by census categories.

Source: [COVID Hospitalizations](https://opendataphilly.org/datasets/covid-hospitalizations/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `covid_hospitalizations_by_week.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the covid_hospitalizations_by_week ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. COVID Hospitalizations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/covid-hospitalizations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
