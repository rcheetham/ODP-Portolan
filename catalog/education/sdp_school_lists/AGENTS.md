# AGENTS.md — School District School Lists

Guidance for AI agents and LLMs working with this collection.

## Overview

The School District of Philadelphia's master list of the District, Charter and Alternative schools in operation, one list per school year since 2017-2018. Each row is a school, with its codes, names, grades, governance, address and leader.

## Accessing the data

There is one Parquet file per school year, at `year=<YYYY-YYYY>/sdp_school_lists.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/education/sdp_school_lists/year=2026-2027/sdp_school_lists.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/education/sdp_school_lists/year=*/sdp_school_lists.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` is text, such as `2026-2027`. It comes from the directory name, not from a
column in the file. A filter on `year` reads only the files of that year.
This is a table without geometry.

## Schema & field notes

The definitions in `table:columns` come from the User Guide sheet of the
District's 2017-2018 workbook. The other notes are measured.

- `ULCS Code`, `SRC School ID`, `PA Code`, `NCES Code`, `AUN Code`, `NSC Code` — the
  codes of the school in six systems. Use `ULCS Code` to follow a school across
  years. `PA Code` repeats in every year, because some schools share one.
- `Year Opened` — a year such as `1889`, but a school year such as `1889-1890` in
  2026-2027.
- `Current Grade Span Served` — text such as `00-08`, where `00` is kindergarten.
  Some years put an apostrophe before it, such as `'00-08`.
- `Grade K`, `Grade 1` … `Grade 12` — `1` when the school serves the grade, else `0`.
  Use these flags, not the grade span, to find the schools for a grade.
- `Governance`, `School Level`, `Admission Type`, `School Reporting Category` — in
  capital letters in 2017-2018 and in mixed case after it. Compare with `upper()`.
- `Admission Type` — `Neighborhood` and `Special Admit` until 2022-2023. From
  2023-2024 the list uses `Catchment` and `Criteria-Based`.
- `GPS Location` — latitude, then longitude, as one text value.
- `Community School` is only in 2017-2018, and `Community School Cohort` only after
  it. `Phasing-In` and `Phasing-Out` are null in 2023-2024. Only 2024-2025 has
  values in `GradeSpan_PhasingOut`. `Active SAC` ends in 2018-2019.

## Data quality & usage notes

- Every column is text. An absent value is null in some years and `N/A` in others.
- The mirror reads the workbook, not the CSV, for 2025-2026 and 2026-2027. Both
  of those CSV files have the damage that the next note describes.
- The 2023-2024 file has damage from a spreadsheet program. Grade spans such as
  `09-12` became dates such as `12-Sep`. `NCES Code` became a rounded number such as
  `4.21899E+11`. Use the grade flags, and take `NCES Code` from another year by
  `ULCS Code`.
- One school is in 2024-2025 twice, with two spellings of its name: ULCS code
  `3388`.
- The lists from 2025-2026 on lack six columns, such as `Phasing-In` and
  `Major Intervention`. They are null in those years.

## Example queries

Schools that serve grade 9 in the newest list, by governance:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT "Governance", count(*) AS schools
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/education/sdp_school_lists/year=2026-2027/sdp_school_lists.parquet')
WHERE "Grade 9" = '1'
GROUP BY 1 ORDER BY schools DESC;
```

Schools in the 2017-2018 list that are not in the 2026-2027 list:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT "ULCS Code", "Publication Name", "Governance"
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/education/sdp_school_lists/year=2017-2018/sdp_school_lists.parquet')
WHERE "ULCS Code" NOT IN (
  SELECT "ULCS Code"
  FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/education/sdp_school_lists/year=2026-2027/sdp_school_lists.parquet'))
ORDER BY 2;
```

## Versions

Each school year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY-YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `sdp_school_lists-<YYYY-YYYY>`, and each earlier file as an `archive` asset.
The update frequency is yearly, for each school year (July to June) ([source](https://opendataphilly.org/datasets/sdp-school-lists/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
