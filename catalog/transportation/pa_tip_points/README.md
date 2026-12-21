# PA Transportation Improvement Projects (Points)

PennDOT Transportation Improvement Projects as derived from the Multi-Modal Project Management System (MPMS).

Source: [PA Transportation Improvement Projects](https://opendataphilly.org/datasets/pa-dot-transportation-improvement-projects/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `pa_tip_points.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PennDOT ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PA_TransportationImprovementProjects_Point2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA Transportation Improvement Projects (Points). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-transportation-improvement-projects/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
