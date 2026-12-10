# Political Wards

Boundaries of the wards (political units) of Philadelphia, developed by the Office of the City Commissioners. Each ward contains no fewer than 10 and no more than 50 divisions.

Source: [Political Wards](https://opendataphilly.org/datasets/political-wards/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Elections / Politics.

## Versions

- `political_wards.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Political_Wards ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Political Wards. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/political-wards/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
