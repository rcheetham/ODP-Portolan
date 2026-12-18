# Storefront Improvement Program Grants Disbursed (by hex bin)

This data set reflects the recipients, award amounts, and project sites for grant money disbursed by the Philadelphia Commerce Department for the Storefront Improvement Program whereby businesses are provided the funds to improve the exterior of their storefront. This collection mirrors the `hex_storefront_improvement` service of the dataset.

Source: [Storefront Improvement Program Grants Disbursed](https://opendataphilly.org/datasets/storefront-improvement-program-grants-disbursed/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `hex_storefront_improvement.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_storefront_improvement ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Storefront Improvement Program Grants Disbursed (by hex bin). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/storefront-improvement-program-grants-disbursed/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
