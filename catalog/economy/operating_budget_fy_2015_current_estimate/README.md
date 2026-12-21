# City Operating Budget (FY2015 Current Estimate)

Proposed, adopted, and estimated operating budgets for City of Philadelphia government. The City's Fiscal Year begins July 1st and ends June 30th. This collection mirrors the `operating_budget_fy_2015_current_estimate` table of the dataset.

Source: [City Operating Budget](https://opendataphilly.org/datasets/city-operating-budget/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance.

## Versions

- `operating_budget_fy_2015_current_estimate.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `operating_budget_fy_2015_current_estimate` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Operating Budget (FY2015 Current Estimate). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-operating-budget/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
