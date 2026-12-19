# Rain Gauges

The purpose of this data is to describe the Rain Gauges both locationally and via their attributes. This data shows the location and attributes of Rain Gauges throughout the City of Philadelphia.

Source: [Rain Gauges](https://opendataphilly.org/datasets/pwd-rain-gauges/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_rain_gauges.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the RAINGAUGES ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Rain Gauges. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-rain-gauges/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
