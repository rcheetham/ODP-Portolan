# Market Value Assessment (MVA)

The Reinvestment Fund’s (TRF) Market Value Analysis (MVAs) is a tool residents and policymakers can use to identify and understand the elements of their local real estate markets. It is an objective, data driven tool built on local administrative data and validated with local experts.

Source: [Market Value Assessment](https://opendataphilly.org/datasets/market-value-assessment/) on OpenDataPhilly. OpenDataPhilly lists it under: Real Estate / Land Records.

## Versions

- `market_value_analysis.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the mva_2023 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Market Value Assessment (MVA). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/market-value-assessment/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
