# 311 Abandoned Vehicles by Hex Bins

Count of 311 reports for abandoned vehicles aggregated hex bins for visualization for Philly Stat 360. Each hexbin is approximately 659 feet on each side or approximately 0.04 sq miles or 4 city blocks.

Source: [311 Abandoned Vehicles by Hex Bins](https://opendataphilly.org/datasets/311-abandoned-vehicles-by-hex-bin/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Transportation.

## Versions

- `hex_abandoned_vehicles.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_abandoned_vehicles ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. 311 Abandoned Vehicles by Hex Bins. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/311-abandoned-vehicles-by-hex-bin/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
