# AGENTS.md — Public School Catchment Areas, Elementary School

Guidance for AI agents and LLMs working with this collection.

## Overview

Catchment areas of the School District of Philadelphia's elementary schools for the current school year. A catchment is the area whose students the school serves by address.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/education/sdp_catchments_es/sdp_catchments_es.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The School District publishes no field definitions for this layer. The zip
holds no metadata. Each note below is measured from the 2026-27 file.

- `ES_ID`, `ES_Name` — the elementary school of the catchment. Both are unique
  on every row, such as `1200` and `Adaire, Alexander`. `ES_ID` is text.
- `MS_ID`, `MS_Name` — the middle-grades school that the catchment feeds.
  Every `MS_ID` is in the `MS_ID` column of
  [sdp_catchments_ms](../sdp_catchments_ms/AGENTS.md), with the same name.
- `HS_ID`, `HS_Name` — the high school that the catchment feeds. Every `HS_ID`
  is in [sdp_catchments_hs](../sdp_catchments_hs/AGENTS.md).
- `GR_ID_K`, `GR_ID_01` … `GR_ID_12` — the school id that serves each grade, from
  kindergarten to grade 12. In most rows it is `ES_ID` for the early grades,
  `MS_ID` for grades 6 to 8, and `HS_ID` for grades 9 to 12. In 1 or 2 rows, a
  grade from 3 to 8 goes to a school that is none of the three. Use these
  columns, not the three ids, to find the school for one grade.
- `ES_Grade`, `MS_Grade`, `HS_Grade` — the grade span of each school, as text.
  `ES_Grade` is `K-8` in 112 rows, `K-5` in 36, `K-4` in 7, `K-6` in 4 and
  `K-2` in 1. When `ES_Grade` is `K-8`, `MS_ID` equals `ES_ID`.
- `id`, `fid`, `OBJECTID` — row numbers that start at 1. The three disagree on
  most rows, and they are null in the earlier years. Do not use them as keys.
- `Shape_Leng`, `Shape_Area` — the perimeter in feet and the area in square
  feet, in the source's Pennsylvania South (ftUS) coordinates. `Shape_Area`
  matches the area of `geometry` in that system.

## Data quality & usage notes

- The catchments do not overlap, and they cover 142.4 square miles, the
  whole city.
- Each elementary catchment lies wholly inside the middle and high catchment
  that its `MS_ID` and `HS_ID` name. So a middle or high catchment is a union
  of elementary catchments.
- A catchment gives the school assigned by address. Charter, magnet and
  citywide admission schools take students from outside it.

## Example queries

The catchment of an address. Use the point of the address in longitude and
latitude. This is City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "ES_Name", "MS_Name", "HS_Name", "GR_ID_06", "GR_ID_09"
FROM read_parquet(getvariable('base') || '/sdp_catchments_es/sdp_catchments_es.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

Catchments per grade span of the elementary school:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "ES_Grade", count(*) AS n
FROM read_parquet(getvariable('base') || '/sdp_catchments_es/sdp_catchments_es.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The elementary catchments whose grade 6 goes to a school other than the middle
school they feed:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "ES_Name", "ES_Grade", "GR_ID_06", "MS_ID"
FROM read_parquet(getvariable('base') || '/sdp_catchments_es/sdp_catchments_es.parquet')
WHERE "GR_ID_06" NOT IN ("ES_ID", "MS_ID");
```

## Earlier school years

The current file is school year 2026-27. The 14 earlier school years, 2012-13 to
2025-26, are archived versions named for the July that starts the year:
`versions/2012-07.parquet` is 2012-13, and `versions/2025-07.parquet` is
2025-26. The School District published each year as a separate shapefile.
The catalog mapped each one to the columns of the current file.

- The number of catchments changes between years. `table:row_count` on each
  `version-` asset in `collection.json` gives it.
- `ES_ID` is unique in every year. Join one year to the next on `ES_ID`, not
  on the name. The spelling of a name changes between years, such as
  `McCall, General George A.` in 2012-13. Some ids of
  2012-13 are not in 2026-27. A school that closed or opened is present only in its own
  years.
- `id` and `fid` are null in every earlier year. Each year has its own
  catchments, so do not join catchments of two years by geometry and expect
  the same shapes.

Which elementary school served City Hall in school year 2015-16:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "ES_ID", "ES_Name"
FROM read_parquet(getvariable('base') || '/sdp_catchments_es/versions/2015-07.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

The elementary school that served City Hall in each year. A list of files reads several years
in one query:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT regexp_extract(filename, '([0-9]{4})-07', 1) AS year_starting, "ES_ID", "ES_Name"
FROM read_parquet([getvariable('base') || '/sdp_catchments_es/versions/2012-07.parquet',
                   getvariable('base') || '/sdp_catchments_es/versions/2018-07.parquet',
                   getvariable('base') || '/sdp_catchments_es/versions/2025-07.parquet'],
                  filename = true)
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526))
ORDER BY 1;
```

## Versions

`sdp_catchments_es.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is yearly, for each school year (July to June) ([source](https://opendataphilly.org/datasets/sdp-school-catchment-areas/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
