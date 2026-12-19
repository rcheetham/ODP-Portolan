# Licenses and Inspections Trade Licenses

Information regarding individuals who have applied for trades licenses such as General Contractor, Master Plumber, and more. Information includes the individual's name, license number, license status, issue date, expiration date, company name, and revenue code.

Source: [Licenses and Inspections Trade Licenses](https://opendataphilly.org/datasets/licenses-and-inspections-trade-licenses/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records.

## Versions

- `li_trade_licenses.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `trade_licenses` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Trade Licenses. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-trade-licenses/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
