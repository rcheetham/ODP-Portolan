# Philadelphia Universities and Colleges

The purpose of this dataset is to provide the geographic locations of the college and universities in Philadelphia along with their attribute data attached to each polygon.

Source: [Philadelphia Universities and Colleges](https://opendataphilly.org/datasets/philadelphia-universities-and-colleges/) on OpenDataPhilly. OpenDataPhilly lists it under: Education.

## Versions

- `universities_colleges.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Universities_Colleges ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Universities and Colleges. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-universities-and-colleges/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
