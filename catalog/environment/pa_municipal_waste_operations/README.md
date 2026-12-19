# PA Municipal Waste Operations

Data includes point-locations and names of Municipal Waste Operations, or a PA Department of Environmental Protection primary facility type related to the Waste Management Municipal Waste Program. Related subtypes included are composting facilities, abandoned landfills, active landfills, and transfer stations.

Source: [PA Municipal Waste Operations](https://opendataphilly.org/datasets/pa-dep-municipal-waste-operations/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pa_municipal_waste_operations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/MunicipalWasteOperations2026_10.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Environmental Protection publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=MunicipalWasteOperations2026_10.xml).

## Citation

Pennsylvania Department of Environmental Protection. PA Municipal Waste Operations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dep-municipal-waste-operations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
