# PA Local Roads

Public roads, including those not maintained by the PA Dept. of Transportation.

Source: [PA Local Roads](https://opendataphilly.org/datasets/pa-dot-local-roads/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `pa_local_roads.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://www.pasda.psu.edu/download/padot/local/PaLocalRoads2026_10.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PaLocalRoads2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA Local Roads. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-local-roads/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
