# Citywide Cleaning Program Tasks

The Office of Clean & Green Initiatives perform two 13-week Citywide Intergovernmental Cleaning events a year. The event includes 13 (or more) City agencies, Departments and partners working together to clean the City of Quality of Life issues.

Source: [Citywide Cleaning Program Tasks](https://opendataphilly.org/datasets/citywide-cleaning-program/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `citywide_cleaning_tasks.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the citywidecleaningprogramtasks ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Citywide Cleaning Program Tasks. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/citywide-cleaning-program/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
