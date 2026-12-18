# Tobacco-Free School Zones (parcels in the zones)

Tobacco-free school zones included in the tobacco retailing regulations. This part of the regulation prohibits new tobacco retailer permits within 500 feet of any K-12 school property parcel. This collection mirrors the `ParcelsIntersectTobFreeZone` service of the dataset.

Source: [Tobacco-Free School Zones](https://opendataphilly.org/datasets/tobacco-free-school-zones/) on OpenDataPhilly. OpenDataPhilly lists it under: Education, Health / Human Services.

## Versions

- `parcels_in_tobacco_free_zones.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the ParcelsIntersectTobFreeZone ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Tobacco-Free School Zones (parcels in the zones). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/tobacco-free-school-zones/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
