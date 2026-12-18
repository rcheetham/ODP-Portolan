# Mini City Halls Locations

Facilitated by the Mayor's Office of Community Engagement, Mini City Halls are community spaces throughout the City - located in each of the 10 Council Districts, where constituents can receive assistance on a range of city services.

Source: [Mini City Halls Locations](https://opendataphilly.org/datasets/mini-city-halls/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `mini_city_halls.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the mini_city_halls ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Mini City Halls Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/mini-city-halls/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
