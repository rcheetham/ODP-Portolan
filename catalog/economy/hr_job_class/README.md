# Civil Service Positions Details (Job Classes)

These datasets show job classification and pay ranges details about Civil Service positions approved by the Civil Service commission and Administrative board. This collection mirrors the `hr_job_class` table of the dataset.

Source: [Civil Service Positions Details](https://opendataphilly.org/datasets/civil-service-positions-details/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy.

## Versions

- `hr_job_class.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `hr_job_class` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Civil Service Positions Details (Job Classes). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/civil-service-positions-details/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
