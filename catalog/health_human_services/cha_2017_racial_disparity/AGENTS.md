# AGENTS.md — Community Health Assessment 2017: Citywide Disparity

Guidance for AI agents and LLMs working with this collection.

## Overview

The 2017 Community Health Assessment datasets are a snapshot in time and have since been restructured and released as the Health of the City Report. For current data, please use the The Health of the City data.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/cha_2017_racial_disparity/cha_2017_racial_disparity.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A table from the 2017 Community Health Assessment of the Department of Public Health. The source calls these tables a snapshot in time. Each row is one health indicator. `dataType` says whether a value is a percentage, a rate or a count. Each other column is one race or ethnicity group.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `Category` — such as `HIV`, `Social Determinants of Health` or `Access to Care`.
- `Indicator` — unique on every row, such as `Access to nearby parks or outdoor space`.
- `dataType` — one of `Percentage`, `Rate` or `Count`. `Percentage` is most rows.
- `dataSource` — 
- `dataSourceYear` — such as `2014/15`, `2016` or `2014`.
- `description` — 
- `Note` — such as `Data are by school year.`. Null on some rows.
- `Total population` — from `0.039` to `9003.8`.
- `Black, non-Hispanic` — from `0.019` to `11271.7`.
- `White, non-Hispanic` — from `0.018` to `7608.8`.
- `Hispanic` — from `0.084` to `7321`.
- `Asian, non-Hispanic` — from `0` to `3040.9`. Null on some rows.
- `subTitle`, `chartComment` — null on every row.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `dataSourceYear`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "dataSourceYear", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/cha_2017_racial_disparity/cha_2017_racial_disparity.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`cha_2017_racial_disparity.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
