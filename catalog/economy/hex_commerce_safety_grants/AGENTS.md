# AGENTS.md — Commerce Safety and Emergency Grants by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

A table showing the count and total dollars of Commerce Safety and Emergency Grants by R9 hex bin.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_safety_grants/hex_commerce_safety_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 resolution 9 cell. It matches `grid_id` in `h3_hex_grid_r9` on every row.
- `total_grants` — the number of safety and security grants in the cell.
- `total_amount` — the grant dollars in the cell.
- `starting_fiscal_year` — `2023` on every row, so the counts run from fiscal year 2023.

## Data quality & usage notes

Cells with no grants are not in the table.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT grid_id, total_grants, total_amount
FROM read_parquet(getvariable('base') || '/economy/hex_commerce_safety_grants/hex_commerce_safety_grants.parquet')
ORDER BY total_grants DESC LIMIT 5;
```

## Versions

`hex_commerce_safety_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-safety-grants-hex/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
