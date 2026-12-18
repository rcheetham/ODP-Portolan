# Arterial Streets

The Arterial layer was developed to aid various city agencies with planning, organizing, and maintaining the streets of the City of Philadelphia. These agencies include PWD, PCPC, Police, BRT, Health, etc.

Source: [Arterial Streets](https://opendataphilly.org/datasets/arterial-streets/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `arterial_streets.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Streets_Arterials ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Arterial Streets. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/arterial-streets/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
