# World Meeting of Families Secure Vehicle Perimeter

Secure vehicle perimeter for the 2015 World Meeting of Families in Philadelphia, PA.

Source: [World Meeting of Families Secure Vehicle Perimeter](https://opendataphilly.org/datasets/world-meeting-of-families-secure-vehicle-perimeter/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation.

## Versions

- `wmof_secure_vehicle_perimeter.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Secure_Vehicle_Perimeter_WMoF ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. World Meeting of Families Secure Vehicle Perimeter. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/world-meeting-of-families-secure-vehicle-perimeter/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
