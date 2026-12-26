# AGENTS.md — Public School Catchment Areas, High School

Guidance for AI agents and LLMs working with this collection.

## Overview

Catchment areas of the School District of Philadelphia's high schools for the current school year. A catchment is the area whose students the school serves by address.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/education/sdp_catchments_hs/sdp_catchments_hs.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The School District publishes no field definitions for this layer. Each note
below is measured from the 2026-27 file.

- `HS_ID`, `HS_Name` — the high school of the catchment. Both are unique on
  every row, such as `1010` and `Bartram, John`. `HS_ID` is text. Two are charter
  schools: `Mastery Charter School at Gratz` and
  `Universal Institute Charter School at Audenried`.
- `HS_Grade` — the grade span of the school. It is `9-12` in 20 rows, and
  `6-12` and `7-12` in 1 each.
- `id`, `fid` — row numbers that start at 1. They are null in the earlier years.
  Do not use them as keys.

## Data quality & usage notes

- The catchments do not overlap, and they cover 142.4 square miles, the
  whole city.
- Each catchment is the union of the elementary catchments in
  [sdp_catchments_es](../sdp_catchments_es/AGENTS.md) with the same `HS_ID`.

## Example queries

The catchment of an address. Use the point of the address in longitude and
latitude. This is City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "HS_ID", "HS_Name", "HS_Grade"
FROM read_parquet(getvariable('base') || '/sdp_catchments_hs/sdp_catchments_hs.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

The area of each high school catchment, in square miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "HS_Name",
       round(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', always_xy := true)) / 27878400, 1) AS sq_mi
FROM read_parquet(getvariable('base') || '/sdp_catchments_hs/sdp_catchments_hs.parquet')
ORDER BY 2 DESC;
```

## Earlier school years

The current file is school year 2026-27. The 14 earlier school years, 2012-13 to
2025-26, are archived versions named for the July that starts the year:
`versions/2012-07.parquet` is 2012-13, and `versions/2025-07.parquet` is
2025-26. The School District published each year as a separate shapefile.
The catalog mapped each one to the columns of the current file.

- The number of catchments changes between years. `table:row_count` on each
  `version-` asset in `collection.json` gives it.
- `HS_ID` is unique in every year. Join one year to the next on `HS_ID`, not
  on the name. The spelling of a name changes between years, such as
  `McCall, General George A.` in 2012-13. Some ids of
  2012-13 are not in 2026-27. A school that closed or opened is present only in its own
  years.
- `id` and `fid` are null in every earlier year. Each year has its own
  catchments, so do not join catchments of two years by geometry and expect
  the same shapes.

Which high school served City Hall in school year 2015-16:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT "HS_ID", "HS_Name"
FROM read_parquet(getvariable('base') || '/sdp_catchments_hs/versions/2015-07.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

The high school that served City Hall in each year. A list of files reads several years
in one query:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/education';

SELECT regexp_extract(filename, '([0-9]{4})-07', 1) AS year_starting, "HS_ID", "HS_Name"
FROM read_parquet([getvariable('base') || '/sdp_catchments_hs/versions/2012-07.parquet',
                   getvariable('base') || '/sdp_catchments_hs/versions/2018-07.parquet',
                   getvariable('base') || '/sdp_catchments_hs/versions/2025-07.parquet'],
                  filename = true)
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526))
ORDER BY 1;
```

## Versions

`sdp_catchments_hs.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is yearly, for each school year (July to June) ([source](https://opendataphilly.org/datasets/sdp-school-catchment-areas/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
