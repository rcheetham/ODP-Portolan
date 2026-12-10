# Census Block Groups (2000)

U.S. Census Bureau census block groups for the 2000 decennial census within Philadelphia, for matching census and American Community Survey data to geography. These boundaries can change every ten years when the decennial census is conducted.

Source: [Census Block Groups](https://opendataphilly.org/datasets/census-block-groups/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Economy, Education, Environment, Health / Human Services, Planning / Zoning, Public Safety.

## Versions

- `census_block_groups_2000.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Census_Block_Groups_2000 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Census Block Groups (2000). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/census-block-groups/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
