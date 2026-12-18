# City Owned Bridges

This layer identifies the point locations of the city owned bridges that are maintained by the Bridge Division of the City of Philadelphia Streets Department.

Source: [City Owned Bridges](https://opendataphilly.org/datasets/city-owned-bridges/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `city_owned_bridges.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the City_Owned_Bridges ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Owned Bridges. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-owned-bridges/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
