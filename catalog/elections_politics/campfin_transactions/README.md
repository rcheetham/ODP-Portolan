# Campaign Finance: All transactions

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the all transactions table.

Source: [Campaign Finance: All transactions](https://opendataphilly.org/datasets/campaign-finance-reports/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `year=<YYYY>/campfin_transactions.parquet` holds the rows whose `transaction_date` falls in that year. Rows without a `transaction_date`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `campfin_transactions` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Campaign Finance: All transactions. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/campaign-finance-reports/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
