# Correctional Facilities Locations (areas)

These layers illustrate 10 correctional facilities in the City, administered by the Philadelphia Prisons System. This collection mirrors the `Correctional_Facilities` service of the dataset.

Source: [Correctional Facilities Locations](https://opendataphilly.org/datasets/correctional-facilities-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `correctional_facilities.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Correctional_Facilities ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Correctional Facilities Locations (areas). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/correctional-facilities-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
