# Traffic Calming Devices by Hexbins

Count of traffic calming devices aggregated into hex bins for visualization for Philly Stat 360.

Source: [Traffic Calming Devices by Hexbins](https://opendataphilly.org/datasets/traffic-calming-devices-by-hex-bins/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation.

## Versions

- `hex_traffic_calming.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_traffic_calming ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Traffic Calming Devices by Hexbins. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/traffic-calming-devices-by-hex-bins/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
