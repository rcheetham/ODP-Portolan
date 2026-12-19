# Licenses and Inspections Commercial Activity Licenses

Commercial Activity Licenses are required by entities doing business in the City of Philadelphia. Information includes license number, application date, issuance date, applicant information, business entity name and other related information.

Source: [Licenses and Inspections Commercial Activity Licenses](https://opendataphilly.org/datasets/licenses-and-inspections-commercial-activity-licenses/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy.

## Versions

- `li_com_act_licenses.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `com_act_licenses` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Commercial Activity Licenses. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-commercial-activity-licenses/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
