# PPR Tree Canopy

2018 data: This dataset was developed as part of an Urban Tree Canopy (UTC) assessment for Philadelphia,Pennsylvania. It shows how tree canopy changed during the period 2008-2018, highlighting trees that were gained or lost during the 10-year period.

Source: [PPR Tree Canopy](https://opendataphilly.org/datasets/ppr-tree-canopy/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services, Parks / Recreation.

## Versions

- `ppr_tree_canopy_change.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the TreeCanopyChange_2008_2018 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PPR Tree Canopy. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ppr-tree-canopy/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
