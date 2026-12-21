# AGENTS.md — COVID-19 Vaccinations (by Sex)

Guidance for AI agents and LLMs working with this collection.

## Overview

COVID datasets are now a snapshot in time from 2020 - December 2024. Shows distribution counts of first and second dose, as well as total dose information for all vaccinations performed by the health department. This collection mirrors the `covid_vaccines_by_sex` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid_vaccines_by_sex/covid_vaccines_by_sex.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The Department of Public Health stopped updating the COVID tables in December 2024, so this table is a snapshot. `etl_timestamp` is the time of the last load. Each row counts the vaccinated people for one sex.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `sex` — unique on every row, such as `F`. Null on some rows.
- `partially_vaccinated` — unique on every row, such as `259`.
- `fully_vaccinated` — unique on every row, such as `451`.
- `boosted` — unique on every row, such as `28`.
- `etl_timestamp` — one value on every row.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `sex`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "sex", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/covid_vaccines_by_sex/covid_vaccines_by_sex.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`covid_vaccines_by_sex.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/covid-19-vaccinations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
