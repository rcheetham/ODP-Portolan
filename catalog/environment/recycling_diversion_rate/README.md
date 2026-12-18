# Recycling Diversion Rate

Rate of recycling per rubbish/recycling district in total tons of recycling divided by the total tons of rubbish (garbage) collected during the given time period, either fiscal year, a fiscal year through a given quarter, or within one quarter.

Source: [Recycling Diversion Rate](https://opendataphilly.org/datasets/recycling-diversion-rate/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `recycling_diversion_rate.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Recycling_Diversion_Rate ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Recycling Diversion Rate. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/recycling-diversion-rate/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
