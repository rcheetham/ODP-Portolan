# Philadelphia Enterprise Zones

Please note that the enterprise zones expired in the early 2000s, therefore this dataset has been archived, and will not be updated, but remains for historical analysis purposes. Data includes commercial and industrial zones, i.e.

Source: [Philadelphia Enterprise Zones](https://opendataphilly.org/datasets/enterprise-zones/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning.

## Versions

- `enterprise_zones_2012.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CityPhilly ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Enterprise Zones. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/enterprise-zones/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
