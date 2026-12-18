# Registered Community Gardens

Locations of community gardens throughout the City of Philadelphia that are registered with the Philadelphia Parks and Recreation's Urban Agriculture Team.

Source: [Registered Community Gardens](https://opendataphilly.org/datasets/registered-community-gardens/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Food, Health / Human Services, Parks / Recreation.

## Versions

- `registered_community_gardens.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Registered_Community_Gardens ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Registered Community Gardens. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/registered-community-gardens/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
