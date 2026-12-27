# School Enrollment and Demographics by School

Students enrolled in each school in Philadelphia by grade, counted on October 1 of each school year. The data starts in 2014-2015. Each row is a school and grade, with counts and percentages by gender, race and ethnicity, English learner status and special education (IEP) status.

Source: [School Enrollment and Demographics by School](https://opendataphilly.org/datasets/sdp-school-enrollment-and-demographics/) on OpenDataPhilly. OpenDataPhilly lists it under: Education.

## Versions

- `year=<YYYY-YYYY>/sdp_enrollment_by_school.parquet` holds one school year.
- The refresh reads a school year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY-YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each school year. The [source page](https://opendataphilly.org/datasets/sdp-school-enrollment-and-demographics/) links them. The files for 2019-2020 to 2023-2024 use other column names, such as `StudentEnrollment` for `allstudents`. The refresh gives them the names of the other years, and changes no value. The 2019-2020 file identifies a school by its SRC school id, in `srcschoolid`, and not by its ULCS code. `ulcscode` is null in that year. The District also publishes workbooks for 2009-2010 to 2013-2014. They have a different layout and are not mirrored.

## License

School District of Philadelphia publishes this data under its [terms](https://cdn.philasd.org/offices/performance/Open_Data/School-District-Data-Sets-Terms-of-Use.pdf).

## Citation

School District of Philadelphia. School Enrollment and Demographics by School. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sdp-school-enrollment-and-demographics/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
