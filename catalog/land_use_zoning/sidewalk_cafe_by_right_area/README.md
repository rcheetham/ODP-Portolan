# Sidewalk Cafe By-Right Area

A 'by-right' sidewalk cafe area refers to a designated, compliant outdoor dining space on a public sidewalk that a restaurant operator may utilize upon obtaining a license, without needing special, discretionary approval from City Council.

Source: [Sidewalk Cafe By-Right Area](https://opendataphilly.org/datasets/streets-sidewalk-cafe-by-right-area/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records, Economy.

## Versions

- `sidewalk_cafe_by_right_area.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the By_Right_Area_Sidewalk_Cafe ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Sidewalk Cafe By-Right Area. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/streets-sidewalk-cafe-by-right-area/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
