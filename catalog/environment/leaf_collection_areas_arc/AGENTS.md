# AGENTS.md — Leaf Collection Areas (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

To identify boundaries for City Leaf Collection Services. This collection mirrors the `Leaf_Collection_Areas_Arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/leaf_collection_areas_arc/leaf_collection_areas_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment with its leaf collection schedule.

- `seg_id` — the street segment. Almost all match `seg_id` in `street_centerline`. A few repeat.
- `bd_name` — the street name, such as `GERMANTOWN`. Some are blank.
- `schedule` — the service text. Null on a few rows.

## Data quality & usage notes

Every schedule in this layer is for 2023. Use `leaf_collection_areas` for the current schedule.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT schedule, count(*) AS segments
FROM read_parquet(getvariable('base') || '/environment/leaf_collection_areas_arc/leaf_collection_areas_arc.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`leaf_collection_areas_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/leaf-collection-areas/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
