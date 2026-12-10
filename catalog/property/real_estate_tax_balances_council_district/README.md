# Real Estate Tax Balances by Council District

Real estate accounts with tax balances, aggregated by council district. The totals include overdue balances in the current tax year and delinquencies from previous tax years. A table without geometry.

Source: [Real Estate Tax Balances by Council District](https://opendataphilly.org/datasets/real-estate-tax-balances/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy, Real Estate / Land Records.

## Versions

- `real_estate_tax_balances_council_district.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the real_estate_tax_balances_council_district ArcGIS table.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Real Estate Tax Balances by Council District. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/real-estate-tax-balances/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
