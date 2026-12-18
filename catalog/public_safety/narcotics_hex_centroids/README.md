# Narcotics Activity Hex Centroids

This dataset represents summarized police activity related to narcotics, including specific actions, values of narcotics seized, cash seized, guns seized, and arrests. Data is aggregated by hex grid and displayed as the centroid point for each grid cell.

Source: [Narcotics Activity Hex Centroids](https://opendataphilly.org/datasets/narcotics-activity-hex-centroids/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Public Safety.

## Versions

- `narcotics_hex_centroids.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the narcotics_hex_centroids ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Narcotics Activity Hex Centroids. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/narcotics-activity-hex-centroids/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
