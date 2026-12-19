# City Employee Earnings

Earnings for all City employees, including elected officials and Court staff, since 2019 up to the most recent quarter. This data does not necessarily represent current salaries of employees and is intended for informational purposes only.

Source: [City Employee Earnings](https://opendataphilly.org/datasets/city-employee-earnings/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy.

## Versions

- `city_employee_earnings.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `employee_earnings` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Employee Earnings. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-employee-earnings/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
