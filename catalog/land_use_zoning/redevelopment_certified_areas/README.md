# Redevelopment Certified Areas

Development certified areas, i.e. areas deemed blighted and eligible for urban renewal by the Philadelphia City Planning Commission under the amended Pennsylvania Urban Redevelopment Law.

Source: [Redevelopment Certified Areas](https://opendataphilly.org/datasets/redevelopment-certified-areas/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Real Estate / Land Records.

## Versions

- `redevelopment_certified_areas.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Redevelopment_Certified_Areas ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Redevelopment Certified Areas. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/redevelopment-certified-areas/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
