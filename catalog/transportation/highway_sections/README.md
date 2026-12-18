# Highway Sections

This layer delineates the fifty-six sections of the Highway Division of the City of Philadelphia Streets Department. Sections can be aggregated into districts and subdivided into subsections.

Source: [Highway Sections](https://opendataphilly.org/datasets/highway-sections/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation, Boundaries.

## Versions

- `highway_sections.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Highway_Sections ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Highway Sections. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/highway-sections/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
