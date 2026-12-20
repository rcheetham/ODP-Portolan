# Licenses and Inspections Complaints

Complaints that were entered via 311 or by an individual in the department. Each row in the table represents a single call. Calls are sometimes bunched into one complaint, all sharing the same unique number.

Source: [Licenses and Inspections Complaints](https://opendataphilly.org/datasets/licenses-and-inspections-complaints/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records, Environment.

## Versions

- `year=<YYYY>/li_complaints.parquet` holds the rows whose `complaintdate` falls in that year. Rows without a `complaintdate`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `complaints` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Complaints. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-complaints/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
