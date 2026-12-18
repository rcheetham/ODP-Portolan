# AGENTS.md — Citywide Cleaning Program Tasks

Guidance for AI agents and LLMs working with this collection.

## Overview

The Office of Clean & Green Initiatives perform two 13-week Citywide Intergovernmental Cleaning events a year. The event includes 13 (or more) City agencies, Departments and partners working together to clean the City of Quality of Life issues.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/citywide_cleaning_tasks/citywide_cleaning_tasks.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one cleaning task.

- `task` — the task type, such as `Sanitation Block Cleaning (after)`, `Vacant Lot Cleanup` or `Graffiti Removal`.
- `created_date`, `last_edited_date` — when the task record was made and last changed.

## Data quality & usage notes

- Some task types come in pairs, one with `(Before)` or `(before)` in the name, such as `Graffiti Removal (Before)` and `Graffiti Removal`. Count one type of each pair when you count jobs.
- Some timestamps repeat on thousands of rows. Group by day or month, not by exact time.
- One row has no geometry.

## Example queries

Tasks per month:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT date_trunc('month', created_date) AS month, task, count(*) AS tasks
FROM read_parquet(getvariable('base') || '/environment/citywide_cleaning_tasks/citywide_cleaning_tasks.parquet')
GROUP BY 1, 2 ORDER BY 1 DESC, 3 DESC LIMIT 10;
```

## Versions

`citywide_cleaning_tasks.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/citywide-cleaning-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
