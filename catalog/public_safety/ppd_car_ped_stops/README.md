# Vehicle & Pedestrian Investigations

Police investigations of pedestrians and vehicles from the Philadelphia Police Department. Provides details related to the location of the investigation, type of investigation, demographics of the individual investigated, and the actions taken.

Source: [Vehicle & Pedestrian Investigations](https://opendataphilly.org/datasets/vehicle-pedestrian-investigations/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `year=<YYYY>/ppd_car_ped_stops.parquet` holds the rows whose `datetimeoccur` falls in that year. Rows without a `datetimeoccur`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `car_ped_stops` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Vehicle & Pedestrian Investigations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/vehicle-pedestrian-investigations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
