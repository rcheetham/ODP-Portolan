# Flood Hazard Zone Layer (Philadelphia County)

Flood hazard zones for Philadelphia County from FEMA's National Flood Hazard Layer, drawn from its Digital Flood Insurance Rate Map database. This collection mirrors the S_FLD_HAZ_AR shapefile of the county download.

Source: [Flood Hazard Zone Layer](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `fema_flood_hazard_zones_philadelphia.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://www.pasda.psu.edu/download/fema/FEMA_NFHL_420757_Philadelphia_20230930.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Federal Emergency Management Agency publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=NFHL_Pennsylvania.xml).

## Citation

Federal Emergency Management Agency. Flood Hazard Zone Layer (Philadelphia County). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
