# PA Residual Waste Operations

Point locations and names of Residual Waste Operations, a PA Department of Environmental Protection primary facility type related to the Waste Management Residual Waste Program. Residual waste is waste generated at an industrial, mining, or wastewater treatment facility.

Source: [PA Residual Waste Operations](https://opendataphilly.org/datasets/pa-dep-residual-waste-operations/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pa_residual_waste_operations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/ResidualWasteOperations2026_10.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Environmental Protection publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=ResidualWasteOperations2026_10.xml).

## Citation

Pennsylvania Department of Environmental Protection. PA Residual Waste Operations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dep-residual-waste-operations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
