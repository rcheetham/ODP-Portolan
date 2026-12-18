# PWD Geotechnical Tests

BACKGROUND - The objective of geotechnical testing is to help determine the suitability of a site for green stormwater infrastructure. The tests are used to calculate infiltration rates at proposed green infrastructure locations and evaluate the lithology at depths sufficient to identify any hydraulically limiting layers that would inhibit vertical infiltration and potentially cause lateral flow.

Source: [PWD Geotechnical Tests](https://opendataphilly.org/datasets/pwd-geotechnical-tests/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning, Real Estate / Land Records.

## Versions

- `pwd_geotechnical_tests.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeotechnicalTest ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PWD Geotechnical Tests. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-geotechnical-tests/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
