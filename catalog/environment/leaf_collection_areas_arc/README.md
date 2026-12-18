# Leaf Collection Areas (boundary lines)

To identify boundaries for City Leaf Collection Services. This collection mirrors the `Leaf_Collection_Areas_Arc` service of the dataset.

Source: [Leaf Collection Areas](https://opendataphilly.org/datasets/leaf-collection-areas/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Environment.

## Versions

- `leaf_collection_areas_arc.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Leaf_Collection_Areas_Arc ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Leaf Collection Areas (boundary lines). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/leaf-collection-areas/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
