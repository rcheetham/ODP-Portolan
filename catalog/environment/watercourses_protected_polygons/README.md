# Watercourses Designated for Protection (polygons)

Hydrographic features included in Philadelphia Hydrology Map. This map was officially adopted by City Council as the official map of Philadelphia Watercourses Designated for Protection on September 13th, 2012. This collection mirrors the `Zoning_Hydrology_Poly_2012` service of the dataset.

Source: [Watercourses Designated for Protection](https://opendataphilly.org/datasets/pwd-watercourses-designated-for-protection/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning.

## Versions

- `watercourses_protected_polygons.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Zoning_Hydrology_Poly_2012 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Watercourses Designated for Protection (polygons). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-watercourses-designated-for-protection/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
