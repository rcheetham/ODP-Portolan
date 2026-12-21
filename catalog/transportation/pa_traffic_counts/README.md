# PA Traffic Counts

Traffic volumes; measured and calculated amounts of vehicle traffic that travel the sections of road.

Source: [PA Traffic Counts](https://opendataphilly.org/datasets/pa-dot-traffic-counts/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `pa_traffic_counts.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PennDOT ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PaTraffic2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA Traffic Counts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-traffic-counts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
