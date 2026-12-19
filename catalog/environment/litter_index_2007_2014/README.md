# ARCHIVED: 2007-2015 Litter Index (2007 to 2014)

The datasets below have been archived and will not receive further updates, but remain available for reference. The up-to-date and more comprehensive Litter Index is available here and will be updated annually going forward. This collection mirrors the `Litter_Index_before_2015` service of the dataset.

Source: [ARCHIVED: 2007-2015 Litter Index](https://opendataphilly.org/datasets/archived-2007-2015-litter-index/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services.

## Versions

- `litter_index_2007_2014.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Litter_Index_before_2015 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. ARCHIVED: 2007-2015 Litter Index (2007 to 2014). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/archived-2007-2015-litter-index/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
