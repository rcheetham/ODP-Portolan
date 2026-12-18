# Combined Sewer Service Area

This layer is dissolved and queried from PWD's internal sewer shed feature class named modelsheds. The polygons in this layer are catchments for sanitary, storm and/or combined sewer flows.

Source: [Combined Sewer Service Area](https://opendataphilly.org/datasets/combined-sewer-service-area/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Real Estate / Land Records.

## Versions

- `combined_sewer_service_area.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Combined_Sewer_Service_Area ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Combined Sewer Service Area. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/combined-sewer-service-area/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
