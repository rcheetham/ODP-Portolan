# Schools Parcels

The parcel locations of public (School District of Philadelphia), charter, private and archdiocesan schools in the City of Philadelphia. Please keep in mind that this data, particularly with regards to enrollment, is constantly changing or is not publicly available.

Source: [Schools Parcels](https://opendataphilly.org/datasets/schools-parcels/) on OpenDataPhilly. OpenDataPhilly lists it under: Education, Real Estate / Land Records.

## Versions

- `schools_parcels.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Schools_Parcels ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Schools Parcels. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/schools-parcels/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
