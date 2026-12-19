# OPS Anti Violence and Overdose Prevention Grants (service areas)

This dataset represents anti-violence and overdose prevention grants administered by the Office of Public Safety. Data includes the program location and ZIP codes served. This collection mirrors the `ops_grants_service_areas` service of the dataset.

Source: [OPS Anti Violence and Overdose Prevention Grants](https://opendataphilly.org/datasets/ops-anti-violence-and-overdose-prevention-grants/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Health / Human Services.

## Versions

- `ops_grant_service_areas.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the ops_grants_service_areas ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. OPS Anti Violence and Overdose Prevention Grants (service areas). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ops-anti-violence-and-overdose-prevention-grants/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
