# AGENTS.md — Recycling Diversion Rate

Guidance for AI agents and LLMs working with this collection.

## Overview

Rate of recycling per rubbish/recycling district in total tons of recycling divided by the total tons of rubbish (garbage) collected during the given time period, either fiscal year, a fiscal year through a given quarter, or within one quarter.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/recycling_diversion_rate/recycling_diversion_rate.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `score` — the diversion rate, from 0 to 30. The source defines it as the tons of recycling divided by the tons of rubbish collected in the district.

## Data quality & usage notes

The table has no area name. Each polygon lies almost entirely inside one collection area of `collection_day_boundaries`. Use a spatial join for the area code.

## Example queries

The diversion rate with the collection area:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT c.disday, r.score
FROM read_parquet(getvariable('base') || '/environment/recycling_diversion_rate/recycling_diversion_rate.parquet') r
JOIN read_parquet(getvariable('base') || '/environment/collection_day_boundaries/collection_day_boundaries.parquet') c
  ON ST_Contains(c.geometry, ST_PointOnSurface(r.geometry))
ORDER BY r.score DESC LIMIT 5;
```

## Versions

`recycling_diversion_rate.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/recycling-diversion-rate/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
