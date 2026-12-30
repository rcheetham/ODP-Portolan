# Professional Services Contracts

The City of Philadelphia's professional services contracts, one file per fiscal quarter from the last quarter of fiscal 2013 to the end of fiscal 2020. Each row is a contract term with its vendor, department, subject, dates, amount and the payments to date.

Source: [Professional Services Contracts](https://opendataphilly.org/datasets/professional-services-contracts/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy.

## Versions

- `year=<YYYY-QN>/professional_services_contracts.parquet` holds one fiscal quarter.
- The refresh reads a fiscal quarter again only when its source file changed. The outgoing file of that quarter stays at `versions/<YYYY-QN>/<version>.parquet` and never changes. `collection.json` lists every quarter and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each fiscal quarter. The [source page](https://opendataphilly.org/datasets/professional-services-contracts/) links them. It gives every quarter the same column names, and writes the dates as dates and the amounts as numbers. It also corrects known errors in the source. In `2016-Q4`, the values of item `132029309` are one column too far to the right, and the refresh moves them back. In `2018-Q4`, the amount of item `162024702` is not a number, and the refresh uses the amount from the quarter before. In `2013-Q4`, the end date of items `1320198`, `92067505`, `112030102` and `122046101` is not a date, and the refresh leaves it empty.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Professional Services Contracts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/professional-services-contracts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
