# AGENTS.md — Civil Service Positions Details (Job Classes)

Guidance for AI agents and LLMs working with this collection.

## Overview

These datasets show job classification and pay ranges details about Civil Service positions approved by the Civil Service commission and Administrative board. This collection mirrors the `hr_job_class` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hr_job_class/hr_job_class.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one civil service job class. `pay_range` joins to `pay_range` in `hr_pay_range`.

- `job_class_code` — unique on every row, such as `1A01`.
- `job_class_title` — unique on every row, such as `Business Enterprise Coordinator`.
- `pay_range` — such as `N025`, `N023` or `N024`.
- `job_class_salary_min` — from `16.85` to `320369`.
- `job_class_salary_max` — from `16.85` to `390912`.
- `union_code` — such as `N`, `M` or `J`.
- `flsa_code` — such as `2E`, `1N` or `2A`.
- `effective_date` — from 1993 to 2026. Null on some rows.
- `family` — such as `3`, `1` or `2`.
- `minimum_level_of_education` — one of `High School/GED`, `College` or `High School`. `High School/GED` is most rows. Null on some rows.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

`job_class_salary_min` and `job_class_salary_max` are hourly on a few rows and annual on the rest.

## Example queries

Rows per `union_code`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "union_code", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/hr_job_class/hr_job_class.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`hr_job_class.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/civil-service-positions-details/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
