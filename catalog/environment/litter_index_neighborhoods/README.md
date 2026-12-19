# Litter Index (neighborhoods)

The Litter Index is used to compare the relative cleanliness of different areas of the city of Philadelphia. This data will be updated annually. This collection mirrors the `Litter_Index_Neighborhoods` service of the dataset.

Source: [Litter Index](https://opendataphilly.org/datasets/litter-index/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services.

## Versions

- `litter_index_neighborhoods.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Litter_Index_Neighborhoods ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Litter Index (neighborhoods). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/litter-index/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
