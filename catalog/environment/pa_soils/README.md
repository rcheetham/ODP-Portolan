# PA Soil Survey (Statewide)

A digital soil survey, the most detailed level of soil geographic data developed by the National Cooperative Soil Survey. PASDA publishes this layer for all of Pennsylvania.

Source: [PA Soil Survey](https://opendataphilly.org/datasets/pa-nrcs-soil-survey/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pa_soils.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://www.pasda.psu.edu/download/soils/Soils_PA_2026.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Natural Resources Conservation Service publishes this data under its [terms](https://opendataphilly.org/datasets/pa-nrcs-soil-survey/).

## Citation

Natural Resources Conservation Service. PA Soil Survey (Statewide). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-nrcs-soil-survey/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
