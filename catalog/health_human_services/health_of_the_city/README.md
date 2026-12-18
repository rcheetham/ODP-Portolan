# Health of the City

The Health of the City report summarizes data on community health in Philadelphia through interactive charts and maps. The Health of the City table contains aggregate metrics on population statistics, social determinants of health, and health outcomes that were used to build this report.

Source: [Health of the City](https://opendataphilly.org/datasets/health-of-the-city/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Education, Food, Health / Human Services.

## Versions

- `health_of_the_city.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the health_of_the_city ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Health of the City. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/health-of-the-city/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
