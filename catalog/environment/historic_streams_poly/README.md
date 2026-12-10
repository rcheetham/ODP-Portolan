# Historic Streams (areas)

Philadelphia streams as mapped by Charles Ellet in 1842, and a previous study of historic streams by the Philadelphia Water Department. This collection holds the stream areas.

Source: [Historic Streams](https://opendataphilly.org/datasets/historic-streams/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `historic_streams_poly.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the HistoricStreams_Poly ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Historic Streams (areas). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/historic-streams/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
