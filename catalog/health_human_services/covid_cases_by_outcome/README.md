# COVID Tests and Cases (by Outcome)

Deidentified, aggregate counts of COVID tests by date, ZIP code and outcome, and of cases by race, age or sex, from the Department of Public Health. The datasets are a snapshot in time from 2020 to December 2024, and categories with fewer than 6 counts are suppressed. This collection mirrors the `covid_cases_by_outcome` table of the dataset.

Source: [COVID Tests and Cases](https://opendataphilly.org/datasets/covid-tests-and-cases/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Health / Human Services.

## Versions

- `covid_cases_by_outcome.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `covid_cases_by_outcome` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. COVID Tests and Cases (by Outcome). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/covid-tests-and-cases/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
