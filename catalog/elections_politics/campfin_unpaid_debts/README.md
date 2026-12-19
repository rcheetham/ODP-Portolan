# Campaign Finance: Unpaid debts

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the unpaid debts table.

Source: [Campaign Finance: Unpaid debts](https://opendataphilly.org/datasets/campaign-finance-reports/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `campfin_unpaid_debts.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `campfin_unpaid_debts` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Campaign Finance: Unpaid debts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/campaign-finance-reports/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
