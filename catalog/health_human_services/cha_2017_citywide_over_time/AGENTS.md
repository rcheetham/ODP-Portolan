# AGENTS.md — Community Health Assessment 2017: Citywide Over Time

Guidance for AI agents and LLMs working with this collection.

## Overview

The 2017 Community Health Assessment datasets are a snapshot in time and have since been restructured and released as the Health of the City Report. For current data, please use the The Health of the City data.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/cha_2017_citywide_over_time/cha_2017_citywide_over_time.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A table from the 2017 Community Health Assessment of the Department of Public Health. The source calls these tables a snapshot in time. Each row is one health indicator. `dataType` says whether a value is a percentage, a rate or a count. Each year column holds the citywide value for that year.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `Category` — such as `Social Determinants of Health`, `Tobacco and Alcohol` or `HIV`.
- `Indicator` — unique on every row, such as `Access to Nearby Parks or Outdoor Space`.
- `dataType` — one of `Percentage`, `Rate` or `Count`. `Percentage` is most rows.
- `dataSource` — such as `Youth Risk Behavior Survey (YRBS)`.
- `dataSourceYear` — such as `2000-2014/15`, `2000-2014` or `2000-2015`.
- `description` — 
- `chartComment` — one value on every row. Null on most rows.
- `Note` — such as `Data are not available for 2005.`. Null on most rows.
- `2000` — from `0.035` to `12183`. Null on most rows.
- `2001` — from `0.061` to `12124`. Null on most rows.
- `2002` — from `0.054` to `11866`. Null on most rows.
- `2003` — from `0.075` to `11523`. Null on most rows.
- `2004` — from `0.068` to `11310`. Null on most rows.
- `2005` — from `0.067` to `11359`. Null on most rows.
- `2006` — from `0.059` to `11635`. Null on some rows.
- `2007` — from `0.041` to `11274`. Null on some rows.
- `2008` — from `0.033` to `10548`. Null on some rows.
- `2009` — from `0.025` to `9976`. Null on some rows.
- `2010` — from `0.023` to `9820`. Null on some rows.
- `2011` — from `0.017` to `9910`. Null on some rows.
- `2012` — from `0.017` to `9822`. Null on some rows.
- `2013` — from `0.015` to `9038`. Null on some rows.
- `2014` — from `0.015` to `9004`. Null on some rows.
- `2015` — from `0.013` to `4837`. Null on some rows.
- `2016` — from `0.013` to `5050`. Null on most rows.
- `subTitle` — null on every row.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `dataType`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "dataType", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/cha_2017_citywide_over_time/cha_2017_citywide_over_time.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`cha_2017_citywide_over_time.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
