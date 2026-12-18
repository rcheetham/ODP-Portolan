# AGENTS.md — Snow Emergency Routes

Guidance for AI agents and LLMs working with this collection.

## Overview

From the Streets Department snow emergency route page When snow accumulations approach emergency status, the Managing Director may declare a snow emergency. Once emergency status is declared, the City's 110 miles of Snow Emergency Routes receive priority.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/snow_emergency_routes/snow_emergency_routes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment on a snow emergency route.

- `seg_id` — the street segment. It is unique. Almost all match `seg_id` in `street_centerline`.
- `stname` — the street name of the segment.
- `on_`, `from_`, `to_` — the route and its ends, such as `CITY BOUNDARY`.
- `from_hundr`, `to_hundred` — the hundred blocks at the ends, such as `800 W` or `UNIT BLOCK`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT on_, count(*) AS segments
FROM read_parquet(getvariable('base') || '/transportation/snow_emergency_routes/snow_emergency_routes.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`snow_emergency_routes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/snow-emergency-routes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
