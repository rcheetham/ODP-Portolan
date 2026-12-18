# Curbs (polygons without cartways)

This data includes curb edges with cartways and curb edges without cartways to represent travelways within the City of Philadelphia and it aids in placement of street centerline. This collection mirrors the `Curbs_No_Cartways` service of the dataset.

Source: [Curbs](https://opendataphilly.org/datasets/curbs/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `curbs_no_cartways.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Curbs_No_Cartways ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Curbs (polygons without cartways). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/curbs/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
