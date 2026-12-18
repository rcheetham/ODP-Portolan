# TMF Emergency Grant Program

This dataset reflects the businesses that received emergency grant funding through The Merchants Fund Emergency Grant Program. The program is administered by The Merchants Fund and funded by the Philadelphia Department of Commerce to support businesses experiencing unexpected emergencies.

Source: [TMF Emergency Grant Program](https://opendataphilly.org/datasets/tmf-emergency-grants/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `tmf_emergency_grants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the tmf_emergency_grant_program ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. TMF Emergency Grant Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/tmf-emergency-grants/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
