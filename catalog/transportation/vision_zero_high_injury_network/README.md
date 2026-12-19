# Vision Zero High Injury Network

This data contains the High Injury Network. It is derived using spatial data analysis of crash data from the Pennsylvania Department of Transportation.

Source: [Vision Zero High Injury Network](https://opendataphilly.org/datasets/vision-zero-high-injury-network/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Parks / Recreation, Planning / Zoning, Public Safety, Transportation.

## Versions

- `vision_zero_high_injury_network.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the high_injury_network_2025 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Vision Zero High Injury Network. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/vision-zero-high-injury-network/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
