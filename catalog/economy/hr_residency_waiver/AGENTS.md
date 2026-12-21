# AGENTS.md — Residency Waivers

Guidance for AI agents and LLMs working with this collection.

## Overview

The table below shows which job positions have received a waiver from the following residency requirements. To get a job with the City, you must fulfill certain residency requirements: -Exempt positions: You must move to Philadelphia within six months after your appointment date.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hr_residency_waiver/hr_residency_waiver.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one job class that received a waiver of the City's residency requirement. `terms` says how long the waiver lasts.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `title` — such as `Real Property Evaluator 1` or `Administrative Technical Trainee`.
- `class_code` — such as `2D16`, `1E03` or `1E70`.
- `date_app` — from 1956 to 2025.
- `terms` — such as `1 year`, `probationary period & 6 months` or `indefinite`. `1 year` is most rows.
- `waiver_number` — from `12` to `2401`.
- `date_app_new_date` — from 1956 to 2025.
- `specialty` — such as `~`, `Bilingual` or `~Bilingual ~General`. Null on most rows.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `terms`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "terms", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/hr_residency_waiver/hr_residency_waiver.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`hr_residency_waiver.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/residency-waivers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
