# Licenses and Inspections: Outstanding Fees and Fines

This dataset shows combined outstanding fee and fine totals for cases where an investigation has been completed and a balance is due. Records from this table can be joined to cases on jobid for more case details, including location.

Source: [Licenses and Inspections: Outstanding Fees and Fines](https://opendataphilly.org/datasets/licenses-and-inspections-outstanding-fees-fines/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records.

## Versions

- `li_outstanding_fees.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the outstanding_case_fees ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections: Outstanding Fees and Fines. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-outstanding-fees-fines/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
