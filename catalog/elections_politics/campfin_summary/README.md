# Campaign Finance: Summary of each filer

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the summary of each filer table.

Source: [Campaign Finance: Summary of each filer](https://opendataphilly.org/datasets/campaign-finance-reports/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `campfin_summary.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `campfin_summary` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Campaign Finance: Summary of each filer. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/campaign-finance-reports/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
