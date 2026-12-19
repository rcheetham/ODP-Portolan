# Green Stormwater Infrastructure (GSI) Planning Parcels

PWD Parcels with fields added that help categorize parcels by Green Stormwater Infrastructure (GSI) Planning program and standardize ownership or ownership category and summarize impervious cover by surface type.

Source: [Green Stormwater Infrastructure](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-gsi-planning-parcels/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Environment, Real Estate / Land Records.

## Versions

- `pwd_gsi_planning_parcels.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GSI_Planning_Parcels ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Green Stormwater Infrastructure (GSI) Planning Parcels. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-gsi-planning-parcels/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
