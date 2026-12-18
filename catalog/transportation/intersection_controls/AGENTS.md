# AGENTS.md — Intersection Controls

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer identifies the active intersection controls for the Street Lighting and Traffic Engineering Divisions of the City of Philadelphia Streets Department.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/intersection_controls/intersection_controls.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one controlled intersection.

- `node_id` — the intersection. Almost all match `node_id` in `street_nodes`. A few repeat.
- `stoptype` — `Conventional`, `All Way` or `Signalized`.
- `led_status` — the LED signal upgrade status, such as `Completed`. Null on most rows.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT c.stoptype, count(*) AS intersections
FROM read_parquet(getvariable('base') || '/transportation/intersection_controls/intersection_controls.parquet') c
GROUP BY 1;
```

## Versions

`intersection_controls.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/intersection-controls/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
