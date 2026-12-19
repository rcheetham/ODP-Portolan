# FEMA Flood Plain (100-year, 2007)

Federal Emergency Management Administration (FEMA) data clipped to Philadelphia. Please note, FEMA is moving away from solely using '100-year' and '500-year' flood terminology by emphasizing the more accurate and technical phrase '1-percent annual chance flood' for a 100-year flood and '0.2-percent annual chance flood' for a 500-year flood, focusing on the probability of occurrence rather than the time frame implied by the 'year' designation. This collection mirrors the `FEMA_100_Flood_Plain_2007` service of the dataset.

Source: [FEMA Flood Plain](https://opendataphilly.org/datasets/fema-flood-plain/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Real Estate / Land Records.

## Versions

- `fema_100_flood_plain_2007.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the FEMA_100_Flood_Plain_2007 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. FEMA Flood Plain (100-year, 2007). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/fema-flood-plain/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
