# InStore Forgivable Loan Program

Contains information about the applicant, business, project, and costs. Used for tracking completed projects; including tracking amounts paid.

Source: [InStore Forgivable Loan Program](https://opendataphilly.org/datasets/instore-forgivable-loan-program/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `instore_program.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the instore_program ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. InStore Forgivable Loan Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/instore-forgivable-loan-program/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
