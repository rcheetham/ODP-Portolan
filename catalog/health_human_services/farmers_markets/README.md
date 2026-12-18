# Farmers' Market Locations

This dataset includes information about farmers' markets in Philadelphia, including contact information, operating hours, and payment options. This information is pulled and compiled from Farmers' Market Managers and Operators and updated throughout the season.

Source: [Farmers' Market Locations](https://opendataphilly.org/datasets/farmers-markets-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Food.

## Versions

- `farmers_markets.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Farmers_Markets ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Farmers' Market Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/farmers-markets-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
