# L&I Enforcement Actions

An enforcement action is L&I’s legally authorized intervention to stop unsafe or unlawful activity, require corrective action, and ensure compliance with city codes through notices, orders, fines, or operational restrictions. This datasets represents enforcement actions of the types listed in the metadata related to L&I cases where an investigation has been completed.

Source: [L&I Enforcement Actions](https://opendataphilly.org/datasets/licenses-and-inspections-enforcement-actions/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `li_enforcement_actions.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the enforcement_actions ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. L&I Enforcement Actions. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-enforcement-actions/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
