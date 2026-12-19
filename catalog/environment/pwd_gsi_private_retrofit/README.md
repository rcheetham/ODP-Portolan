# Green Stormwater Infrastructure Private Projects (retrofits)

Private Green Stormwater Infrastructure Project data in a tabular relational database. Location point data is digitized manually with a tracking number. This collection mirrors the `GSI_Private_Projects_Retrofit` service of the dataset.

Source: [Green Stormwater Infrastructure Private Projects](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-private-projects/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_gsi_private_retrofit.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GSI_Private_Projects_Retrofit ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Green Stormwater Infrastructure Private Projects (retrofits). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-private-projects/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
