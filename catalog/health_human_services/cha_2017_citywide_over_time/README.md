# Community Health Assessment 2017: Citywide Over Time

The 2017 Community Health Assessment datasets are a snapshot in time and have since been restructured and released as the Health of the City Report. For current data, please use the The Health of the City data.

Source: [Community Health Assessment 2017: Citywide Over Time](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `cha_2017_citywide_over_time.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://raw.githubusercontent.com/CityOfPhiladelphia/community-health-explorer/gh-pages/_data/2017/citywide_over_time.csv.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Community Health Assessment 2017: Citywide Over Time. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
