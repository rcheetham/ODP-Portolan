# AGENTS.md — H3 Hex Grid (resolution 8)

Guidance for AI agents and LLMs working with this collection.

## Overview

This is the H3 (https://h3geo.org/) hex grid covering Philadelphia. H3 indexes points and shapes into a hexagonal grid. This collection mirrors the `h3_hex_grid_r8` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/h3_hex_grid_r8/h3_hex_grid_r8.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 cell index as hexadecimal text. It is unique. The `88` prefix marks resolution 8.

## Data quality & usage notes

The grid covers the city and reaches past the city limits at the edges.

## Example queries

Count polling places in each cell:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT h.grid_id, count(*) AS polling_places
FROM read_parquet(getvariable('base') || '/boundaries/h3_hex_grid_r8/h3_hex_grid_r8.parquet') h
JOIN read_parquet(getvariable('base') || '/elections_politics/polling_places/polling_places.parquet') p
  ON ST_Contains(h.geometry, p.geometry)
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`h3_hex_grid_r8.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/hex-grids/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
