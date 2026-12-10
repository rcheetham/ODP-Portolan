# Political Ward Divisions

Boundaries of the ward divisions (subunits of wards) in Philadelphia. The first two digits of a four-digit division identifier give the ward.

Source: [Political Ward Divisions](https://opendataphilly.org/datasets/political-ward-divisions/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Elections / Politics.

## Versions

- `political_divisions.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Political_Divisions ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Political Ward Divisions. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/political-ward-divisions/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
