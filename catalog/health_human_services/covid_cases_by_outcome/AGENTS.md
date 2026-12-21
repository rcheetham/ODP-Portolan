# AGENTS.md — COVID Tests and Cases (by Outcome)

Guidance for AI agents and LLMs working with this collection.

## Overview

Deidentified, aggregate counts of COVID tests by date, ZIP code and outcome, and of cases by race, age or sex, from the Department of Public Health. The datasets are a snapshot in time from 2020 to December 2024, and categories with fewer than 6 counts are suppressed. This collection mirrors the `covid_cases_by_outcome` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid_cases_by_outcome/covid_cases_by_outcome.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The Department of Public Health stopped updating the COVID tables in December 2024, so this table is a snapshot. `etl_timestamp` is the time of the last load. Categories with fewer than 6 counts are suppressed. Each row counts the people with one test result and one outcome.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `test_result` — one of `positive` or `negative`. `positive` is most rows.
- `covid_outcome` — unique on every row, such as `died`.
- `count` — unique on every row, such as `5516`.
- `etl_timestamp` — one value on every row.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `covid_outcome`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "covid_outcome", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/covid_cases_by_outcome/covid_cases_by_outcome.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`covid_cases_by_outcome.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/covid-tests-and-cases/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
