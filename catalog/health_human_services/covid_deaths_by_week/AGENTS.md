# AGENTS.md — COVID Deaths

Guidance for AI agents and LLMs working with this collection.

## Overview

The City's COVID datasets are a snapshot in time from 2020 to December 2024. This table gives COVID deaths by week.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid_deaths_by_week/covid_deaths_by_week.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The table has no geometry. One row is one week.

- `week_of_death` — the week, as text in `YYYY-MM-DD` form. Null on one row.
- `count_` — the deaths, as text. The source writes `<10` for a suppressed small count.
- `etl_timestamp` — the same time on every row, the last load.

## Data quality & usage notes

- The City stopped the table in December 2024.
- Two weeks at the end of a year appear twice with different counts.
- Cast `count_` with `TRY_CAST`. The `<10` rows become null.

## Example queries

Deaths per year, without the suppressed weeks:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT left(week_of_death, 4) AS year, sum(TRY_CAST(count_ AS INTEGER)) AS deaths, count(*) FILTER (WHERE count_ = '<10') AS suppressed_weeks
FROM read_parquet(getvariable('base') || '/health_human_services/covid_deaths_by_week/covid_deaths_by_week.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`covid_deaths_by_week.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/covid-deaths/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
