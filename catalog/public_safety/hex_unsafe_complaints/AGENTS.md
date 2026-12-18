# AGENTS.md — Licenses and Inspections Unsafe Property Complaints by Hex Bins

Guidance for AI agents and LLMs working with this collection.

## Overview

Count of completed unsafe property complaints aggregated using the H3 resolution 9 hex bins for visualization for Philly Stat 360. Hex bin information: - Average area: 1126125 square feet - Average side length: 659 feet - Average diameter: 1317 feet.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/hex_unsafe_complaints/hex_unsafe_complaints.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 resolution 9 cell. It matches `grid_id` in `h3_hex_grid_r9` on every row.
- `count_` — the unsafe building complaints in the cell.
- `avg_days` — the average days to respond, from 0 to 7.

## Data quality & usage notes

Cells with no complaints are not in the table.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT grid_id, count_, avg_days
FROM read_parquet(getvariable('base') || '/public_safety/hex_unsafe_complaints/hex_unsafe_complaints.parquet')
ORDER BY count_ DESC LIMIT 5;
```

## Versions

`hex_unsafe_complaints.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/unsafe-property-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
