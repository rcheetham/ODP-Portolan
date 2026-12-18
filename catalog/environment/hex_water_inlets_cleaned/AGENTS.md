# AGENTS.md — Cleaned Water Inlets by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

Count of water inlets cleaned, aggregated using the H3 resolution 9 hex bins for visualization for Philly Stat 360.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/hex_water_inlets_cleaned/hex_water_inlets_cleaned.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 resolution 9 cell. It matches `grid_id` in `h3_hex_grid_r9` on every row.
- `inlets_cleaned` — the storm water inlets cleaned in the cell.
- `starting_date` — the same timestamp on every row, the start of the count.

## Data quality & usage notes

Cells with no cleaned inlets are not in the table.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT grid_id, inlets_cleaned
FROM read_parquet(getvariable('base') || '/environment/hex_water_inlets_cleaned/hex_water_inlets_cleaned.parquet')
ORDER BY inlets_cleaned DESC LIMIT 5;
```

## Versions

`hex_water_inlets_cleaned.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-inlets-cleaned/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
