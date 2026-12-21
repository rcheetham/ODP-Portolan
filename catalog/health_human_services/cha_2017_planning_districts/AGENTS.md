# AGENTS.md — Community Health Assessment 2017: Planning Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

The 2017 Community Health Assessment datasets are a snapshot in time and have since been restructured and released as the Health of the City Report. For current data, please use the The Health of the City data.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/cha_2017_planning_districts/cha_2017_planning_districts.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A table from the 2017 Community Health Assessment of the Department of Public Health. The source calls these tables a snapshot in time. Each row is one health indicator. `dataType` says whether a value is a percentage, a rate or a count. Each other column is one planning district.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `Category` — such as `Social Determinants of Health`, `HIV` or `Access to Care`.
- `Indicator` — unique on every row, such as `Access to Nearby Parks or Outdoor Space`.
- `dataType` — one of `Percentage`, `Rate` or `Count`. `Percentage` is most rows.
- `dataSource` — 
- `dataSourceYear` — such as `2016`, `2014` or `2012-2015`.
- `description` — 
- `Note` — Null on some rows.
- `Central` — from `0.004` to `5484.8`.
- `Central Northeast` — from `0.017` to `6433.6`. Null on some rows.
- `Lower Far Northeast` — from `0` to `7058.6`. Null on some rows.
- `Lower North` — from `0.014` to `14588.1`. Null on some rows.
- `Lower Northeast` — from `0` to `11571.6`.
- `Lower Northwest` — from `0` to `6033.3`. Null on some rows.
- `Lower South` — from `0` to `2590`. Null on some rows.
- `Lower Southwest` — from `0` to `10894.7`. Null on some rows.
- `North` — from `0.017` to `12861.2`.
- `North Delaware` — from `0.007` to `8971.8`.
- `River Wards` — such as `0.000`, `.` or `0.012`. Null on some rows.
- `South` — from `0` to `9238.7`.
- `University-Southwest` — from `0` to `9172.6`. Null on some rows.
- `Upper Far Northeast` — such as `0.333`, `0.000` or `.`. Null on some rows.
- `Upper North` — from `0` to `8831.8`.
- `Upper Northwest` — from `0` to `8535.4`.
- `West` — from `0` to `11868.1`.
- `West Park` — from `0` to `7717.4`. Null on some rows.
- `subTitle`, `chartComment` — null on every row.

## Data quality & usage notes

The table has no geometry.

`River Wards` and `Upper Far Northeast` are text, because one row holds `.` for a missing value. Cast them with `TRY_CAST`.

## Example queries

Rows per `dataSourceYear`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "dataSourceYear", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/cha_2017_planning_districts/cha_2017_planning_districts.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`cha_2017_planning_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
