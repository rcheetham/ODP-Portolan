# Schools

Data includes points identifying public schools, charter schools, many private schools, school annexes, and athletic fields and facilities. The types of data were extended from previous schools layers in order to assist the Streets Department in their school signage and crosswalk initiatives.

Source: [Schools](https://opendataphilly.org/datasets/schools/) on OpenDataPhilly. OpenDataPhilly lists it under: Education, Real Estate / Land Records.

## Versions

- `schools.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Schools ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Schools. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/schools/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
