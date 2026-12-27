# School District School Lists

The School District of Philadelphia's master list of the District, Charter and Alternative schools in operation, one list per school year since 2017-2018. Each row is a school, with its codes, names, grades, governance, address and leader.

Source: [School District School Lists](https://opendataphilly.org/datasets/sdp-school-lists/) on OpenDataPhilly. OpenDataPhilly lists it under: Education.

## Versions

- `year=<YYYY-YYYY>/sdp_school_lists.parquet` holds one school year.
- The refresh reads a school year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY-YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each school year. The [source page](https://opendataphilly.org/datasets/sdp-school-lists/) links them. Every column is text, as published. Each year holds every column that any year has. A column that a year's file lacks is null in that year. The 2017-2018 workbook also has a User Guide sheet, which is not mirrored. The District also publishes a workbook for 2001-2002 to 2016-2017. It has different columns and is not mirrored.

## License

School District of Philadelphia publishes this data under its [terms](https://cdn.philasd.org/offices/performance/Open_Data/School-District-Data-Sets-Terms-of-Use.pdf).

## Citation

School District of Philadelphia. School District School Lists. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sdp-school-lists/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
