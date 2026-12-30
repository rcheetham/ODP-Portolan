# Vision Zero Crash Data (2013 to 2017)

Crashes in Philadelphia from 2013 to 2017 that were not on an interstate road, from the Pennsylvania Department of Transportation (PennDOT). The City uses the data for policy planning and analysis to support the Vision Zero program.

Source: [Vision Zero Crash Data](https://opendataphilly.org/datasets/vision-zero-crash-data/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation.

## Versions

- `crashes_2013_2017_vision_zero.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `crash_data_collision_crash_2013_2017_vz` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Vision Zero Crash Data (2013 to 2017). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/vision-zero-crash-data/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
