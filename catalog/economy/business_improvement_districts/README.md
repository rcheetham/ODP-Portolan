# Business Improvement Districts (BID)

This data set provides geographic boundaries and basic information for Philadelphia’s 15 Business Improvement Districts (BID) as well the University City District and Sports Complex District. More information available here This data set may be helpful to property owners, property purchasers or title companies seeking to know if a property exists within a BID.

Source: [Business Improvement Districts](https://opendataphilly.org/datasets/business-improvement-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `business_improvement_districts.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the business_improvement_districts ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Business Improvement Districts (BID). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/business-improvement-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
