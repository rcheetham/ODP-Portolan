# Street Centerlines

The Streets Department's street centerline, used citywide as a base layer. It is for reference only and does not represent exact engineering specifications.

Source: [Street Centerlines](https://opendataphilly.org/datasets/street-centerlines/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records, Transportation.

## Versions

- `street_centerline.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Street_Centerline ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Street Centerlines. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/street-centerlines/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
