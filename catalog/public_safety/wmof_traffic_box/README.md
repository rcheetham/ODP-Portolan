# World Meeting of Families Traffic Box

Traffic box for the 2015 World Meeting of Families in Philadelphia, PA. The boundaries and bordering streets were released during a press conference at City Hall on August 5th, 2015.

Source: [World Meeting of Families Traffic Box](https://opendataphilly.org/datasets/world-meeting-of-families-traffic-box/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation, Public Safety.

## Versions

- `wmof_traffic_box.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the WMoF_TrafficBox ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. World Meeting of Families Traffic Box. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/world-meeting-of-families-traffic-box/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
