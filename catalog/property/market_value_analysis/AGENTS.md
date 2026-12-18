# AGENTS.md — Market Value Assessment (MVA)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Reinvestment Fund’s (TRF) Market Value Analysis (MVAs) is a tool residents and policymakers can use to identify and understand the elements of their local real estate markets. It is an objective, data driven tool built on local administrative data and validated with local experts.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/market_value_analysis/market_value_analysis.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one Census block group, rated in the Market Value Analysis.

- `geoid` — the 12-digit block group GEOID. It is unique. Most values match `geoid10` in `census_block_groups_2010`.
- `mvadrr` — the market type, such as `Middle-Stable` or `Weak-Stable`. A single space marks block groups without a rating.
- `clusterletter` — the cluster letter. A single space marks block groups without a rating.
- `split` — 0 or 1. Most rows are 0.
- The other columns are the City's abbreviations, such as `msp2022`, `pvac_r1`, `chhoo` and `drr2122`. The source gives no definitions, and this catalog does not guess them. Get them from the MVA report before you interpret a column.
- Columns whose names start with `p` hold values from 0 to 1. Most other columns hold counts or dollar amounts.

## Data quality & usage notes

- Block groups with no sales have zeros in the price columns. Exclude them before you compare prices.

## Example queries

Block groups for each market type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT mvadrr, count(*) AS block_groups, median(msp2022) AS median_price
FROM read_parquet(getvariable('base') || '/property/market_value_analysis/market_value_analysis.parquet')
WHERE trim(mvadrr) <> ''
GROUP BY 1 ORDER BY 3 DESC;
```

## Versions

`market_value_analysis.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/market-value-assessment/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
