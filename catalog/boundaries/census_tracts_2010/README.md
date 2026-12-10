# Census Tracts (2010)

U.S. Census Bureau census tracts for the 2010 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher adjusted them to the City's Standard Boundary Format. These boundaries can change every ten years when the decennial census is conducted.

Source: [Census Tracts](https://opendataphilly.org/datasets/census-tracts/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Economy, Education, Health / Human Services, Planning / Zoning.

## Versions

- `census_tracts_2010.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Census_Tracts_2010 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Census Tracts (2010). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/census-tracts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
