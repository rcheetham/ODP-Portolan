# Tobacco Retailer Density Caps

Tobacco Retailer Density Caps for each planning district included in the tobacco retailing regulations. This part of the regulation prohibits new tobacco retailer permits in capped planning districts.

Source: [Tobacco Retailer Density Caps](https://opendataphilly.org/datasets/tobacco-retailer-density-caps/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Planning / Zoning.

## Versions

- `tobacco_retailer_density_caps.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the TobRetailerDensityCaps ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Tobacco Retailer Density Caps. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/tobacco-retailer-density-caps/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
