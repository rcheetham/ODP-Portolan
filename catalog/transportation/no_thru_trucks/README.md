# Non-Thru Streets for Trucks

To map streets with no through trucks in the City of Philadelphia.

Source: [Non-Thru Streets for Trucks](https://opendataphilly.org/datasets/non-thru-streets-for-trucks/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Real Estate / Land Records, Transportation.

## Versions

- `no_thru_trucks.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the No_thru_Trucks ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Non-Thru Streets for Trucks. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/non-thru-streets-for-trucks/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
