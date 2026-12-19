# Water Department Grants Disbursed

Collection Process: This data set reflects the recipients, award amounts, and project sites for grant money disbursed by the Philadelphia Water Department. It includes the Stormwater Management Incentive Program, the Soak It Up!

Source: [Water Department Grants Disbursed](https://opendataphilly.org/datasets/pwd-water-department-grants-disbursed/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_soak_it_up_sites.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GSI_SoakItUp_Adoption_Sites ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Water Department Grants Disbursed. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-water-department-grants-disbursed/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
