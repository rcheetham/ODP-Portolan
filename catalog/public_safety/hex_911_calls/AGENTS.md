# AGENTS.md — 911 Emergency Calls by Hex Bins

Guidance for AI agents and LLMs working with this collection.

## Overview

The number of 911 calls received categorized by priority and aggregated into hex bins.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/hex_911_calls/hex_911_calls.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `gridid` — the H3 resolution 8 cell. It matches `grid_id` in `h3_hex_grid_r8` on every row. Note the different column name.
- `total_calls` — 911 calls in the cell. It equals the sum of the three priority columns on every row.
- `high_priority`, `medium_priority`, `low_priority` — calls by priority.

## Data quality & usage notes

Some cells have zero calls. The source does not give the period of the counts in the table.

## Example queries

The cells with the most high-priority calls:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT gridid, high_priority, total_calls,
       round(high_priority / total_calls, 3) AS high_share
FROM read_parquet(getvariable('base') || '/public_safety/hex_911_calls/hex_911_calls.parquet')
WHERE total_calls > 0
ORDER BY high_priority DESC LIMIT 5;
```

## Versions

`hex_911_calls.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/911-calls-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
