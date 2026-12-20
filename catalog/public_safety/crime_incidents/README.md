# Crime Incidents

The Philadelphia Police Department publishes "Crime incidents from the Philadelphia Police Department. Part I crimes include violent offenses such as aggravated assault, rape, arson, among others. Part II crimes include simple assault, prostitution, gambling, fraud, and other non-violent offenses."

Source: [Crime Incidents](https://opendataphilly.org/datasets/crime-incidents/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `year=<YYYY>/crime_incidents.parquet` holds the rows whose `dispatch_date_time` falls in that year. Rows without a `dispatch_date_time`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `incidents_part1_part2` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Crime Incidents. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/crime-incidents/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
