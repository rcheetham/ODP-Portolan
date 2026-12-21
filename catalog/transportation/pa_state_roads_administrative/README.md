# PA State Roads (Administrative)

State-owned and maintained public roads within Pennsylvania as extracted from the PENNDOT Roadway Management System (RMS). Includes fields describing pavement type, traffic volumes and other information.

Source: [PA State Roads](https://opendataphilly.org/datasets/pa-dot-state-roads/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `pa_state_roads_administrative.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PennDOT ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PaAdministrativeState_Roads2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA State Roads (Administrative). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-state-roads/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
