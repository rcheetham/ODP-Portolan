# PPR Hydration Stations

Locations of hydration station and water fountains on or near Philadelphia Parks and Recreation (PPR) assets.

Source: [PPR Hydration Stations](https://opendataphilly.org/datasets/ppr-hydration-stations/) on OpenDataPhilly. OpenDataPhilly lists it under: Parks / Recreation.

## Versions

- `ppr_hydration_stations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PPR_Hydration_Stations ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PPR Hydration Stations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ppr-hydration-stations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
