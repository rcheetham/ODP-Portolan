# H3 Hex Grid (resolution 10)

This is the H3 (https://h3geo.org/) hex grid covering Philadelphia. H3 indexes points and shapes into a hexagonal grid. This collection mirrors the `h3_hex_grid_r10` service of the dataset.

Source: [H3 Hex Grid](https://opendataphilly.org/datasets/hex-grids/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries.

## Versions

- `h3_hex_grid_r10.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the h3_hex_grid_r10 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. H3 Hex Grid (resolution 10). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/hex-grids/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
