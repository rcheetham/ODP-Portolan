# Sanitation Convenience Centers

Sites where residents can drop off household trash and recycling.

Source: [Sanitation Convenience Centers](https://opendataphilly.org/datasets/sanitation-convenience-centers/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services.

## Versions

- `sanitation_convenience_centers.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Sanitation_Convenience_Centers ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Sanitation Convenience Centers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sanitation-convenience-centers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
