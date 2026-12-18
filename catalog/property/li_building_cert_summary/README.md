# Licenses and Inspections Building Certifications (summary)

Certain buildings in the City of Philadelphia require periodic inspections. These inspections are performed by licensed inspection companies. This collection mirrors the `BUILDING_CERT_SUMMARY` service of the dataset.

Source: [Licenses and Inspections Building Certifications](https://opendataphilly.org/datasets/licenses-and-inspections-building-certifications/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `li_building_cert_summary.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the BUILDING_CERT_SUMMARY ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Building Certifications (summary). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-building-certifications/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
