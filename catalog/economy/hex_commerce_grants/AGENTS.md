# AGENTS.md — Commerce Grants by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

Count of Commerce grants aggregated using H3 resolution 9 hex bins for visualization for Philly Stat 360. Commerce grants include: -Philadelphia Business Lending Network Incentive Grant Program -Catalyst Fund -Quality Jobs Program -Fair Chance Hiring Initiative -Neighborhood Funding Stream Program Hex bin information: Average area: 1126125 sq feet (0.04 sq miles) Average side length: 659 feet Average diameter: 1317 feet.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_grants/hex_commerce_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 resolution 9 cell. It matches `grid_id` in `h3_hex_grid_r9` on every row.
- `total_grants` — the number of Commerce grants in the cell.
- `total_amount` — the grant dollars in the cell.
- `starting_fiscal_year` — `2022` on every row, so the counts run from fiscal year 2022.

## Data quality & usage notes

Cells with no grants are not in the table. Join from `h3_hex_grid_r9` with a left join to show them as zero.

## Example queries

The cells with the most grant dollars:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT grid_id, total_grants, total_amount
FROM read_parquet(getvariable('base') || '/economy/hex_commerce_grants/hex_commerce_grants.parquet')
ORDER BY total_amount DESC LIMIT 5;
```

## Versions

`hex_commerce_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/commerce-grants-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
