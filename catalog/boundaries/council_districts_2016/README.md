# City Council Districts (2016)

Philadelphia City Council district boundaries as the city publishes them for 2016. The current districts are in `council_districts_2024`.

Source: [City Council Districts](https://opendataphilly.org/datasets/city-council-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics, Boundaries.

## Versions

- `council_districts_2016.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Council_Districts_2016 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Council Districts (2016). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-council-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
