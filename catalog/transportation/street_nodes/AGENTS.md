# AGENTS.md — Street Nodes

Guidance for AI agents and LLMs working with this collection.

## Overview

The street nodes layer was developed for use by agencies citywide including PWD, PCPC, Police, BRT, Health, etc.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_nodes/street_nodes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one node of the street network.

- `node_id` — the node. It is unique. `intersection_controls` and `school_crossing_guards` join on it.
- `int_id` — the intersection. Several nodes can share one intersection.
- `intersecti` — the intersection name, such as `ZINKOFF BLVD & CUL DE SAC EAST`.
- `update_` — the last edit.
- `arc_`, `streetcl_`, `streetcl_i`, `x_coord`, `y_coord` — null on every row.

## Example queries

Signalized intersections by name:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT n.intersecti
FROM read_parquet(getvariable('base') || '/transportation/street_nodes/street_nodes.parquet') n
JOIN read_parquet(getvariable('base') || '/transportation/intersection_controls/intersection_controls.parquet') c USING (node_id)
WHERE c.stoptype = 'Signalized'
LIMIT 5;
```

## Versions

`street_nodes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-nodes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
