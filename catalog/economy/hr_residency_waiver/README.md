# Residency Waivers

The table below shows which job positions have received a waiver from the following residency requirements. To get a job with the City, you must fulfill certain residency requirements: -Exempt positions: You must move to Philadelphia within six months after your appointment date.

Source: [Residency Waivers](https://opendataphilly.org/datasets/residency-waivers/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy.

## Versions

- `hr_residency_waiver.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `hr_residency_waiver` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Residency Waivers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/residency-waivers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
