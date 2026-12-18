# 911 Emergency Calls by Hex Bins

The number of 911 calls received categorized by priority and aggregated into hex bins.

Source: [911 Emergency Calls by Hex Bins](https://opendataphilly.org/datasets/911-calls-by-hex-bin/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `hex_911_calls.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_911_calls ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. 911 Emergency Calls by Hex Bins. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/911-calls-by-hex-bin/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
