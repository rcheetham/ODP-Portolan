# Aerial Photography (imagery) (2017 tile index)

Data includes aerial photography of the City of Philadelphia. This collection mirrors the `Tile_Index_2017_3in` service of the dataset.

Source: [Aerial Photography](https://opendataphilly.org/datasets/aerial-photography/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning, Real Estate / Land Records.

## Versions

- `aerial_tile_index_2017.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Tile_Index_2017_3in ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Aerial Photography (imagery) (2017 tile index). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/aerial-photography/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
