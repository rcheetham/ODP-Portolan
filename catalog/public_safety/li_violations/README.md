# L&I Code Violations

The Department of Licenses and Inspections publishes "Violations issued by the Department of Licenses and Inspections in reference to the Philadelphia Building Construction and Occupancy Code."

Source: [L&I Code Violations](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Real Estate / Land Records.

## Versions

- `year=<YYYY>/li_violations.parquet` holds the rows whose `violationdate` falls in that year. Rows without a `violationdate`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `violations` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. L&I Code Violations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
