# Free Wi-Fi Locations

These dataset, dashboard and app tools identify what city-owned sites have free public Wi-Fi available. Between 2025 and 2026, all of these sites are slated to receive fiber install and Meraki Wi-Fi routers that greatly increase the speed and quality of available Wi-Fi.

Source: [Free Wi-Fi Locations](https://opendataphilly.org/datasets/free-wifi/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `free_wifi_locations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the free_city_wifi_locations ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Free Wi-Fi Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/free-wifi/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
