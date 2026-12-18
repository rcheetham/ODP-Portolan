# AGENTS.md — Storefront Improvement Program Grants Disbursed (by hex bin)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set reflects the recipients, award amounts, and project sites for grant money disbursed by the Philadelphia Commerce Department for the Storefront Improvement Program whereby businesses are provided the funds to improve the exterior of their storefront. This collection mirrors the `hex_storefront_improvement` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hex_storefront_improvement/hex_storefront_improvement.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 resolution 9 cell. It matches `grid_id` in `h3_hex_grid_r9` on every row.
- `count_` — the number of storefront improvement grants in the cell.
- `sum_` — the grant dollars in the cell.

## Data quality & usage notes

The point records behind these cells are in `storefront_improvement`. Cells with no grants are not in the table.

## Example queries

Cells with both storefront grants and Commerce grants:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT s.grid_id, s.count_ AS storefront_grants, c.total_grants AS commerce_grants
FROM read_parquet(getvariable('base') || '/economy/hex_storefront_improvement/hex_storefront_improvement.parquet') s
JOIN read_parquet(getvariable('base') || '/economy/hex_commerce_grants/hex_commerce_grants.parquet') c USING (grid_id)
ORDER BY s.count_ DESC LIMIT 5;
```

## Versions

`hex_storefront_improvement.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/storefront-improvement-program-grants-disbursed/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
