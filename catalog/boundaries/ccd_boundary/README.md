# Center City District Boundary

Center City District encompasses 120 blocks and more than 4500 individual properties. The mission is to keep Center City clean, safe, and fun.

Source: [Center City District Boundary](https://opendataphilly.org/datasets/center-city-district-boundary-business-improvement-district/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Boundaries.

## Versions

- `ccd_boundary.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CCD_BOUNDARY ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Center City District Boundary. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/center-city-district-boundary-business-improvement-district/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
