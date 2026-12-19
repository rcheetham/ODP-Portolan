# Philadelphia Free Food and Meal Sites

The City of Philadelphia Office of Children and Families (OCF) partners with local food banks to find locations in the city for meal sites. The food banks provide information such as address, hours of operation, and eligibility that OCF enters to feed the meal site finder application.

Source: [Philadelphia Free Food and Meal Sites](https://opendataphilly.org/datasets/free-food-and-meal-sites/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `free_meal_sites.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the free_meal_sites ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Free Food and Meal Sites. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/free-food-and-meal-sites/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
