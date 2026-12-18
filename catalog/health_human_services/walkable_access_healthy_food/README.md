# ARCHIVED: Philadelphia Food Access (walkable access)

The City archived this dataset and does not update it. The Neighborhood Food Retail dataset replaces it. This collection mirrors the `Walkable_Access_Healthy_Food` service of the dataset.

Source: [ARCHIVED: Philadelphia Food Access](https://opendataphilly.org/datasets/archived-philadelphia-food-access/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Food, Health / Human Services.

## Versions

- `walkable_access_healthy_food.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Walkable_Access_Healthy_Food ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. ARCHIVED: Philadelphia Food Access (walkable access). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/archived-philadelphia-food-access/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
