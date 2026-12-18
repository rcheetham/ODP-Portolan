# Vacant Property Indicators Percentage by Block (buildings)

Block by block percentages across Philadelphia showing the percentages of properties (buildings and lots) in each block considered likely to be vacant by the city's Vacant Property Indicators Model. This collection mirrors the `Vacant_Block_Percent_Building` service of the dataset.

Source: [Vacant Property Indicators Percentage by Block](https://opendataphilly.org/datasets/vacant-property-indicators-percentage-by-block/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records.

## Versions

- `vacant_block_percent_building.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Vacant_Block_Percent_Building ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Vacant Property Indicators Percentage by Block (buildings). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/vacant-property-indicators-percentage-by-block/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
