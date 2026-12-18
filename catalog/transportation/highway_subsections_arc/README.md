# Highway Subsections (boundary lines)

The subsection layer was developed to aid the Highway Division in the planning, organizing, and maintaining of the streets within each of the fifty-six sections. Examples include: paving, snow removal, concrete maintenance, and the monitoring/repairing of ditches and potholes. This collection mirrors the `Highway_Subsections_arc` service of the dataset.

Source: [Highway Subsections](https://opendataphilly.org/datasets/highway-subsections/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `highway_subsections_arc.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Highway_Subsections_arc ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Highway Subsections (boundary lines). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/highway-subsections/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
