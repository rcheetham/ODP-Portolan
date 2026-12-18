# AGENTS.md — Parks and Recreation Park Tree Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon boundaries of PPR's Urban Forestry Park Tree district boundaries.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/ppr_parktree_districts/ppr_parktree_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ppr_pk_tree_district_id` — `NE`, `NW` or `S`.
- `ppr_pk_tree_district_name` — `Northeast`, `Northwest` or `South`.
- `comments` — `Adopted in 7/2020` on every row.

## Example queries

Trees in the PPR inventory per park tree district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.ppr_pk_tree_district_name, count(*) AS trees
FROM read_parquet(getvariable('base') || '/boundaries/ppr_parktree_districts/ppr_parktree_districts.parquet') d
JOIN read_parquet(getvariable('base') || '/environment/ppr_tree_inventory/ppr_tree_inventory.parquet') t
  ON ST_Contains(d.geometry, t.geometry)
GROUP BY 1 ORDER BY 1;
```

## Versions

`ppr_parktree_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-tree-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
