# Cleaned Water Inlets by Hex Bin

Count of water inlets cleaned, aggregated using the H3 resolution 9 hex bins for visualization for Philly Stat 360.

Source: [Cleaned Water Inlets by Hex Bin](https://opendataphilly.org/datasets/pwd-inlets-cleaned/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `hex_water_inlets_cleaned.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_water_inlets ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Cleaned Water Inlets by Hex Bin. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-inlets-cleaned/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
