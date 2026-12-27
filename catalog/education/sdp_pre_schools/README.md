# School District Pre-School Information

Pre-kindergarten programs of the School District of Philadelphia, one list per school year since 2017-2018. Each row is a site, with its school code, name, address, phone number and program. The data does not include charter schools.

Source: [School District Pre-School Information](https://opendataphilly.org/datasets/sdp-pre-school-information/) on OpenDataPhilly. OpenDataPhilly lists it under: Education.

## Versions

- `year=<YYYY-YYYY>/sdp_pre_schools.parquet` holds one school year.
- The refresh reads a school year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY-YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each school year. The [source page](https://opendataphilly.org/datasets/sdp-pre-school-information/) links them. Every column is text, as published. The 2024-2025 rows come from the second sheet of the 2023-2024 workbook. One row of that sheet gave its `SCHOOL_YEAR` as 2023-2024, and the refresh corrects it to 2024-2025. `ECE_PROGRAM` is null before 2019-2020, because those files lack it. The District also publishes a 2013-2014 file with different columns, which is not mirrored.

## License

School District of Philadelphia publishes this data under its [terms](https://cdn.philasd.org/offices/performance/Open_Data/School-District-Data-Sets-Terms-of-Use.pdf).

## Citation

School District of Philadelphia. School District Pre-School Information. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sdp-pre-school-information/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
