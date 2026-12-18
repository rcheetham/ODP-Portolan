# Streets Composite Layer

The composite layer is an arc layer, consisting of street centerline arcs, city boundary arcs, generalized rail arcs, generalized hydrography arcs. This is a layer used by many departments to create boundaries.

Source: [Streets Composite Layer](https://opendataphilly.org/datasets/streets-composite-layer/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `streets_composite.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the composite ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Streets Composite Layer. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/streets-composite-layer/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
