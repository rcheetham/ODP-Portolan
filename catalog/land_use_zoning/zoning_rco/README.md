# Registered Community Organizations (RCO) Boundaries

Boundaries of Registered Community Organizations (RCO) as established under the City of Philadelphia Zoning Code enacted December 15, 2011 and made effective August 22, 2012.

Source: [Registered Community Organizations](https://opendataphilly.org/datasets/registered-community-organizations-rco-boundaries/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning.

## Versions

- `zoning_rco.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Zoning_RCO ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Registered Community Organizations (RCO) Boundaries. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/registered-community-organizations-rco-boundaries/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
