# Streets Dept Code Violation Notices

A code violation notice is issued from the Streets Department when a person has violated one or more codes in the City of Philadelphia or violated one or more Streets Department rules and regulations. Addresses have been generalized to the hundred-block level. The dataset does not include all notices, because some are issued as paper tickets.

Source: [Streets Dept Code Violation Notices](https://opendataphilly.org/datasets/streets-code-violation-notices/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Real Estate / Land Records.

## Versions

- `year=<YYYY>/streets_code_violation_notices.parquet` holds the rows whose `date_added` falls in that year. Rows without a `date_added`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `streets_code_violation_notices` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Streets Dept Code Violation Notices. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/streets-code-violation-notices/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
