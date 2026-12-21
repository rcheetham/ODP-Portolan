# Exterior Violation Cleanups

Dates and locations of when lots were cleaned (removing weeds, debris, etc.) through the City of Philadelphia's Community Life Improvement Program.

Source: [Exterior Violation Cleanups](https://opendataphilly.org/datasets/exterior-violation-cleanups/) on OpenDataPhilly. OpenDataPhilly lists it under: Real Estate / Land Records.

## Versions

- `exterior_violation_cleanups.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `exterior_violation_cleanups` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Exterior Violation Cleanups. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/exterior-violation-cleanups/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
