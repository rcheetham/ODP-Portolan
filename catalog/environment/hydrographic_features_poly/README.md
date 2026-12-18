# Hydrology (areas)

Locations of surface water features (rivers, creeks, ponds, reservoirs) and water beneath city bridges and adjacent to city borders. Separate files are available for each waterbody (and watershed) in KML form, or as a whole in Shapefile form. This collection mirrors the `Hydrographic_Features_Poly` service of the dataset.

Source: [Hydrology](https://opendataphilly.org/datasets/hydrology/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning, Real Estate / Land Records.

## Versions

- `hydrographic_features_poly.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Hydrographic_Features_Poly ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Hydrology (areas). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/hydrology/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
