# Housing Counseling Agencies

DHCD has long supported neighborhood-based and citywide organizations offering housing counseling services to low- and moderate-income people. DHCD-funded services provided by these agencies include mortgage counseling, default and delinquency counseling, tenant support and housing consumer education.

Source: [Housing Counseling Agencies](https://opendataphilly.org/datasets/housing-counseling-agencies/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Health / Human Services, Real Estate / Land Records.

## Versions

- `housing_counseling_agencies.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the HousingCounselingAgencies ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Housing Counseling Agencies. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/housing-counseling-agencies/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
