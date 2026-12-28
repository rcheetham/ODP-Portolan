# AGENTS.md — School Enrollment and Demographics by District and Sector

Guidance for AI agents and LLMs working with this collection.

## Overview

Students enrolled in Philadelphia's schools by sector and grade, counted on October 1 of each school year. The data starts in 2014-2015. Each row is a sector and grade, with counts and percentages by gender, race and ethnicity, English learner status and special education (IEP) status.

## Accessing the data

There is one Parquet file per school year, at `year=<YYYY-YYYY>/sdp_enrollment_by_district.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/education/sdp_enrollment_by_district/year=2026-2027/sdp_enrollment_by_district.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/education/sdp_enrollment_by_district/year=*/sdp_enrollment_by_district.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` is text, such as `2026-2027`. It comes from the directory name, not from a
column in the file. A filter on `year` reads only the files of that year.
This is a table without geometry.

## Schema & field notes

The District publishes no field definitions for this table. The notes come
from its OpenDataPhilly page, from its own column names, and from the data.

- `schoolyear` — the same value as `year`.
- `sector`, `subsector` — the type of school. `District` has one subsector. `Charter`
  has `Phila Charters`, `Cyber Charters` and, from 2016-2017, `Non Phila Charters`.
  `Alternative` and `Non Public Special Education` have two each.
- `gradelevel` — a grade, or `All Grades` for the total. The total equals the sum of
  the grades. Filter to one or the other, or each student counts twice.
- `allstudents` — the number of students. Each group below has a count, and a
  percentage of `allstudents` from 0 to 100 in the column that ends in `pct`.
- `ell`, `notell` — English learners and other students.
- `iep`, `notiep` — students with and without an Individualized Education Program.
- `female`, `male` — the source page says that they leave out non-binary students
  and students with unknown gender. Their sum can be below `allstudents`.
- `indian`, `asian`, `black`, `hispanic`, `mult`, `hawaiian`, `white` — race and
  ethnicity. The names in the 2019-2020 to 2023-2024 files are American Indian,
  Asian, Black/African American, Hispanic, Multi Race, Pacific Islander and White.
  The source page says that they leave out students with unknown ethnicity.
- `ceppct` — the economically disadvantaged rate under the Community Eligibility
  Provision (CEP). It is only on `All Grades` rows.

## Data quality & usage notes

- `gradelevel` is `00` to `12`, where `00` is kindergarten. In 2025-2026 the
  source writes `0` to `9` without the zero in front. Use `lpad(gradelevel, 2, '0')`
  to compare years, on rows that are not `All Grades`.
- `gradelevel` is `PK` for some rows in 2014-2015 and 2015-2016.
- No row gives the total of every sector. Sum the `All Grades` rows for it.
- This table has sectors that [sdp_enrollment_by_school](../sdp_enrollment_by_school/AGENTS.md)
  does not have, such as cyber charters. The two totals differ.
- Every year here has rows with the sector `Charter`. The source page says that
  the years before 2019-2020 do not include charter schools. The files without
  them are those for 2009-2010 to 2013-2014, which this collection leaves out.

## Example queries

Students per year in District schools and in each type of charter:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, subsector, allstudents
FROM read_parquet('s3://opendataphilly/odp-portolan/education/sdp_enrollment_by_district/year=*/sdp_enrollment_by_district.parquet', hive_partitioning = true)
WHERE gradelevel = 'All Grades' AND sector IN ('District', 'Charter')
ORDER BY subsector, year;
```

## Versions

Each school year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY-YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `sdp_enrollment_by_district-<YYYY-YYYY>`, and each earlier file as an `archive` asset.
The update frequency is yearly, for each school year (July to June) ([source](https://opendataphilly.org/datasets/sdp-school-enrollment-and-demographics/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
