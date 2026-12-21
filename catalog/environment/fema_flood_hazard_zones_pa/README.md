# Flood Hazard Zone Layer (Pennsylvania)

Flood hazard zones from FEMA's National Flood Hazard Layer, drawn from its Digital Flood Insurance Rate Map database. PASDA publishes this layer for all of Pennsylvania.

Source: [Flood Hazard Zone Layer](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning.

## Versions

- `fema_flood_hazard_zones_pa.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the FEMA_NationalFloodHazardLayer_PA ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Federal Emergency Management Agency publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=NFHL_Pennsylvania.xml).

## Citation

Federal Emergency Management Agency. Flood Hazard Zone Layer (Pennsylvania). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
