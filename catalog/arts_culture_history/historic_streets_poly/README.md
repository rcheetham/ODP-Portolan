# Historic Streets (areas)

To map older streets with historical value in the City of Philadelphia. This collection mirrors the `Historic_Streets_Poly` service of the dataset.

Source: [Historic Streets](https://opendataphilly.org/datasets/historic-streets/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Transportation.

## Versions

- `historic_streets_poly.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Historic_Streets_Poly ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Historic Streets (areas). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/historic-streets/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
