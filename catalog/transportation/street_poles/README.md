# Street Poles

This layer was developed to aid the Street Lighting Division in planning, referencing, and maintaining the active street poles within the City of Philadelphia. Examples include: providing information regarding group replacement projects and any individual edits, using tables from layer for billing, and aiding cityworks.

Source: [Street Poles](https://opendataphilly.org/datasets/street-poles/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Real Estate / Land Records, Transportation.

## Versions

- `street_poles.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Street_Poles ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Street Poles. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/street-poles/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
