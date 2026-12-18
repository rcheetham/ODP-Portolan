# Bridge Locations

This layer was developed to aid the Bridge Division in maintaining and referencing the bridges of the City of Philadelphia. Examples include: routing trucks with height and weight restrictions through out the city, maintenance, and obtaining bridge number.

Source: [Bridge Locations](https://opendataphilly.org/datasets/bridge-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `bridge_locations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Bridge_Locations ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Bridge Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/bridge-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
