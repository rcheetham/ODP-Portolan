# AGENTS.md — Leaf Collection Areas

Guidance for AI agents and LLMs working with this collection.

## Overview

To identify boundaries for City Leaf Collection Services. This collection mirrors the `Leaf_Collection_Areas` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/leaf_collection_areas/leaf_collection_areas.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `district` — the leaf collection district. Some districts have two polygons.
- `weeknum` — the week of service.
- `schedule` — the service text, such as `2026 Mechanical Service on 11/25 & ...` or `Saturday Bag Dropoff`.
- `sanarea` — the sanitation area, `0` to `6`. `sanitation_areas` has no area `0`.
- `fid_polygon`, `leaf2005_`, `leaf2005_i`, `w1` to `w4` — null on every row.

## Data quality & usage notes

The schedule is for the current year. `leaf_collection_areas_arc` still carries the 2023 schedule.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT weeknum, schedule, count(*) AS areas
FROM read_parquet(getvariable('base') || '/environment/leaf_collection_areas/leaf_collection_areas.parquet')
GROUP BY 1, 2 ORDER BY 1;
```

## Versions

`leaf_collection_areas.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/leaf-collection-areas/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
