# AGENTS.md — School District Pre-School Information

Guidance for AI agents and LLMs working with this collection.

## Overview

Pre-kindergarten programs of the School District of Philadelphia, one list per school year since 2017-2018. Each row is a site, with its school code, name, address, phone number and program. The data does not include charter schools.

## Accessing the data

There is one Parquet file per school year, at `year=<YYYY-YYYY>/sdp_pre_schools.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/education/sdp_pre_schools/year=2024-2025/sdp_pre_schools.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/education/sdp_pre_schools/year=*/sdp_pre_schools.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` is text, such as `2024-2025`. It comes from the directory name, not from a
column in the file. A filter on `year` reads only the files of that year.
This is a table without geometry.

## Schema & field notes

The District publishes no field definitions for this table. Each note is
measured.

- `SCHOOL_YEAR` — the same value as `year`.
- `SCHOOL_CODE` — the code of the site. It is unique within a year. Most
  codes are not in [sdp_school_lists](../sdp_school_lists/AGENTS.md), so do not
  use it to join the two tables.
- `ECE_PROGRAM` — the group that runs the program. `ECH Partners` is the most
  common value. Other values name a District network, such as `Network 6`. It is
  null before 2019-2020, because those files lack the column.
- `GRADE_LEVEL` — `PRE-KINDERGARTEN` on every row.
- `SCHOOL_LEVEL_DESC` — `EARLY CHILDHOOD` on every row but one.
- `ZIP_CODE`, `PHONE_NUMBER` — text. The table has no coordinates.

## Data quality & usage notes

- `CITY` is in capital letters until 2019-2020 and in mixed case after it. One row
  has `PHLADELPHIA`.
- The table does not include charter schools, as the source page says.
- The source gives one 2024-2025 row the `SCHOOL_YEAR` 2023-2024. The mirror
  corrects it to 2024-2025. No other value differs from the source.

## Example queries

Sites per school year and program:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, "ECE_PROGRAM", count(*) AS sites
FROM read_parquet('s3://opendataphilly/odp-portolan/education/sdp_pre_schools/year=*/sdp_pre_schools.parquet', hive_partitioning = true)
WHERE year >= '2019-2020'
GROUP BY ALL ORDER BY year, sites DESC;
```

Sites in one ZIP code in the newest list:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT "SCHOOL_NAME", "ADDRESS", "PHONE_NUMBER"
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/education/sdp_pre_schools/year=2024-2025/sdp_pre_schools.parquet')
WHERE "ZIP_CODE" LIKE '19143%'
ORDER BY 1;
```

## Versions

Each school year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY-YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `sdp_pre_schools-<YYYY-YYYY>`, and each earlier file as an `archive` asset.
The update frequency is yearly, for each school year (July to June) ([source](https://opendataphilly.org/datasets/sdp-pre-school-information/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
