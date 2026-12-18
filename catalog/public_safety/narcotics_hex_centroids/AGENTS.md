# AGENTS.md — Narcotics Activity Hex Centroids

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset represents summarized police activity related to narcotics, including specific actions, values of narcotics seized, cash seized, guns seized, and arrests. Data is aggregated by hex grid and displayed as the centroid point for each grid cell.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/narcotics_hex_centroids/narcotics_hex_centroids.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is the centroid of one H3 cell for one month.

- `grid_id` — the H3 resolution 10 cell. It matches `grid_id` in `h3_hex_grid_r10` on every row. A cell repeats for each month.
- `month` — the first day of the month.
- `arrests` — narcotics arrests in the cell and month.
- `total_value` — the value of narcotics seized.
- `guns`, `cash` — guns and cash seized.

## Example queries

Monthly totals:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT month, sum(arrests) AS arrests, sum(guns) AS guns
FROM read_parquet(getvariable('base') || '/public_safety/narcotics_hex_centroids/narcotics_hex_centroids.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`narcotics_hex_centroids.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/narcotics-activity-hex-centroids/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
