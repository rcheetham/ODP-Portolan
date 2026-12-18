# AGENTS.md — Kensington Commerce Grants by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

The dollar amount and count of three types of Commerce grants aggregated by resolution 9 hex bins in Kensington area, including storefront grants, business growth grants, and safety and emergency grants. The dataset is used for the 'Economic Opportunities' tab on the Kensington Dashboard.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hex_kensington_commerce_grants/hex_kensington_commerce_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one H3 cell, one grant type and one period.

- `grid_id` — the H3 resolution 9 cell. It matches `grid_id` in `h3_hex_grid_r9` on every row. A cell repeats for each grant type and period.
- `grant_type` — `Safety and Emergency Grants`, `Business Growth Grants` or `Storefront Grants`.
- `period` — a fiscal year such as `FY2025`, or `Since Jan 1, 2024`.
- `periodstartdate` — the start of the period.
- `total_grants`, `total_amount` — the grants and dollars in the cell for that type and period.

## Data quality & usage notes

The `Since Jan 1, 2024` rows overlap the fiscal year rows. Do not sum across all periods. Pick either the fiscal years or the single `Since Jan 1, 2024` period.

## Example queries

Grants per type and fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT period, grant_type, sum(total_grants) AS grants
FROM read_parquet(getvariable('base') || '/economy/hex_kensington_commerce_grants/hex_kensington_commerce_grants.parquet')
WHERE period LIKE 'FY%'
GROUP BY 1, 2 ORDER BY 1, 2;
```

## Versions

`hex_kensington_commerce_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/kensington-commerce-grants-by-hex/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
