# AGENTS.md — School Crossing Guards Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

School crossing guard location data is used by Engineers and Public Safety to ensure the safety of children and other pedestrians when they cross streets around school zones.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/school_crossing_guards/school_crossing_guards.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `address` — the intersection, such as `ACADEMY & BYBERRY`. Some values start with a space.
- `node_id` — the street intersection. It matches `node_id` in `street_nodes` on every row. A few nodes have more than one post.

## Example queries

Crossing guard posts with the full intersection name:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT g.address, n.intersecti
FROM read_parquet(getvariable('base') || '/public_safety/school_crossing_guards/school_crossing_guards.parquet') g
JOIN read_parquet(getvariable('base') || '/transportation/street_nodes/street_nodes.parquet') n USING (node_id)
LIMIT 5;
```

## Versions

`school_crossing_guards.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/school-crossing-guard-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
