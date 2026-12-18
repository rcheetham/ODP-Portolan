# City Facilities (Master Facilities Database)

An inventory of buildings and other fixed assets owned, leased, or operated by the City of Philadelphia including buildings, structures, and properties (not including surplus properties). Also known as the Master Facilities Database.

Source: [City Facilities](https://opendataphilly.org/datasets/city-facilities-master-facilities-database/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Parks / Recreation, Real Estate / Land Records.

## Versions

- `city_facilities.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the City_Facilities_pub ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Facilities (Master Facilities Database). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-facilities-master-facilities-database/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
