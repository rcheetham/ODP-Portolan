# OHS Point-in-Time (PIT) Zones

Office of Homeless Services (OHS) Point-in-Time (PIT) zones for the Point-in-Time count of the number of people experiencing homelessness.

Source: [OHS Point-in-Time](https://opendataphilly.org/datasets/ohs-point-in-time-zones/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Boundaries.

## Versions

- `ohs_pit_zones.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the ohs_pit_zones ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. OHS Point-in-Time (PIT) Zones. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ohs-point-in-time-zones/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
