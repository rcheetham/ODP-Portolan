# AGENTS.md — Community Health Assessment 2017: Ten Largest US Cities

Guidance for AI agents and LLMs working with this collection.

## Overview

The 2017 Community Health Assessment datasets are a snapshot in time and have since been restructured and released as the Health of the City Report. For current data, please use the The Health of the City data.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/cha_2017_top_10_cities/cha_2017_top_10_cities.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A table from the 2017 Community Health Assessment of the Department of Public Health. The source calls these tables a snapshot in time. Each row is one health indicator. `dataType` says whether a value is a percentage, a rate or a count. Each other column is one large US city or county, and `CityOrCounty` says which.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `Category` — such as `Social Determinants of Health`, `Cancer Screening and Prevention` or `Tobacco and Alcohol`.
- `Indicator` — such as `Adult Diabetes Prevalence` or `Adult Excessive Drinking`.
- `dataType` — one of `Percentage` or `Rate`. `Percentage` is most rows.
- `dataSource` — such as `Youth Risk Behavior Survey (YRBS)`.
- `dataSourceYear` — such as `2015`, `2013` or `2014`. `2015` is most rows.
- `dataSource2` — Null on most rows.
- `dataSourceYear2` — `2015` on every row that has a value. Null on most rows.
- `description` — 
- `chartComment` — such as `Data are at the city level.` or `Data are at the county level.`.
- `Note` — Null on some rows.
- `Philadelphia` — from `0.035` to `9521`. Null on some rows.
- `New York City` — from `0.052` to `585.8`. Null on some rows.
- `NYC-Bronx` — from `0.024` to `6720`. Null on most rows.
- `NYC-Kings` — from `0.024` to `5371`. Null on most rows.
- `Los Angeles-Los Angeles` — from `0.044` to `4934`. Null on some rows.
- `Chicago-Cook` — from `0.03` to `6572`. Null on some rows.
- `Houston-Harris` — from `0.05` to `6510`. Null on some rows.
- `Phoenix-Maricopa` — from `0.047` to `6136`. Null on some rows.
- `San Antonio-Bexar` — from `0.037` to `6861`. Null on some rows.
- `San Diego-San Diego` — from `0.036` to `4746`. Null on some rows.
- `Dallas-Dallas` — from `0.039` to `6841`. Null on some rows.
- `San Jose-Santa Clara` — from `0.023` to `3661`. Null on some rows.
- `Nationwide` — from `0.048` to `6601`. Null on some rows.
- `CityOrCounty` — one of `City` or `County`. `City` is most rows.
- `subTitle` — null on every row.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `dataSourceYear`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "dataSourceYear", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/cha_2017_top_10_cities/cha_2017_top_10_cities.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`cha_2017_top_10_cities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
