# AGENTS.md — Choice Neighborhoods

Guidance for AI agents and LLMs working with this collection.

## Overview

The Choice Neighborhoods program is administered by the U.S. Department of Housing and Urban Development (HUD).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/choice_neighborhoods/choice_neighborhoods.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name` — the neighborhood, such as `Sharswood-Blumberg` or `Bartram`.
- `type` — `Implementation` or `Planning`.
- `status` — `In Progress (Active)` or `Complete (Inactive)`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT name, type, status
FROM read_parquet(getvariable('base') || '/land_use_zoning/choice_neighborhoods/choice_neighborhoods.parquet')
ORDER BY 1;
```

## Versions

`choice_neighborhoods.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/choice-neighborhoods/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
