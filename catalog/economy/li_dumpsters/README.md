# Licenses and Inspections Dumpsters

This dataset contains tabular data about dumpsters that are serviced by a licensed business. Dumpsters in this dataset can be joined to dumpster business licenses to obtain the approximate locations of dumpsters.

Source: [Licenses and Inspections Dumpsters](https://opendataphilly.org/datasets/licenses-and-inspections-dumpsters/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Health / Human Services.

## Versions

- `li_dumpsters.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the dumpsters ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Dumpsters. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-dumpsters/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
