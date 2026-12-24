# OpenStreetMap Restaurants

Restaurants mapped by OpenStreetMap volunteers inside the Philadelphia city boundary. Get A List Of builds the list from OpenStreetMap.

Source: [OpenStreetMap Restaurants](https://opendataphilly.org/datasets/osm-business-lists/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy.

## Versions

- `osm_restaurants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeoJSON file at https://getalistof.com/data/lists/restaurants/philadelphia-pa.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Get A List Of publishes this data under its [terms](https://opendatacommons.org/licenses/odbl/1-0/).

## Citation

Get A List Of. OpenStreetMap Restaurants. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/osm-business-lists/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
