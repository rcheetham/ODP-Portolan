# PPR Friends Group

Friends groups registered with the Philadelphia Parks and Recreation Stewardship team.

Source: [PPR Friends Group](https://opendataphilly.org/datasets/ppr-friends-group/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Parks / Recreation, Planning / Zoning.

## Versions

- `ppr_friends_groups.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PPR_Friends_Groups ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PPR Friends Group. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ppr-friends-group/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
