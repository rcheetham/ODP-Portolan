# Major Watersheds - Philadelphia

Polygon feature class representing major watersheds in Philadelphia. Data was developed originally from either USGS and the 2004 Sanborn DEM (digital elevation model) using ArcHydro watershed extraction tools.

Source: [Major Watersheds - Philadelphia](https://opendataphilly.org/datasets/pwd-major-watersheds-philadelphia/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning, Real Estate / Land Records.

## Versions

- `pwd_major_watersheds.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Major_Watersheds_Phila ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Major Watersheds - Philadelphia. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-major-watersheds-philadelphia/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
