# Census Blocks (2000)

U.S. Census Bureau census blocks for the 2000 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher altered this block map to align with the City's street centerline. These boundaries can change every ten years when the decennial census is conducted.

Source: [Census Blocks](https://opendataphilly.org/datasets/census-blocks/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Economy, Education, Health / Human Services, Planning / Zoning, Public Safety, Real Estate / Land Records.

## Versions

- `census_blocks_2000.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Census_Blocks_2000 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Census Blocks (2000). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/census-blocks/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
