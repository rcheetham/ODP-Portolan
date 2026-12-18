# West Philadelphia Promise Zone

Area designated by the U.S. Department of Housing and Urban Development deeming West Philadelphia as a Promise Zone.

Source: [West Philadelphia Promise Zone](https://opendataphilly.org/datasets/west-philadelphia-promise-zone/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Education, Health / Human Services, Planning / Zoning.

## Versions

- `west_philadelphia_promise_zone.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Philadelphia_Promise_Zone ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. West Philadelphia Promise Zone. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/west-philadelphia-promise-zone/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
