# AGENTS.md — City Operating Budget (FY2017 Proposed)

Guidance for AI agents and LLMs working with this collection.

## Overview

Proposed, adopted, and estimated operating budgets for City of Philadelphia government. The City's Fiscal Year begins July 1st and ends June 30th. This collection mirrors the `operating_budget_fy_2017_proposed` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/operating_budget_fy_2017_proposed/operating_budget_fy_2017_proposed.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one budget line: an amount for one department, fund and class of spending. `total` is in dollars. The City's fiscal year runs from July 1 to June 30.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `fund` — such as `General Fund`, `Grants Revenue Fund` or `Aviation Fund`. `General Fund` is most rows.
- `department` — such as `Commerce`, `Streets` or `Office of Innovation and Technology`.
- `class_id` — such as `100`, `200` or `300`.
- `class` — such as `Personal Services`, `Purchase of Services` or `Materials, Supplies & Equipment`.
- `total` — from `0` to `1300350000`.
- `fiscal_year` — `2017` on every row.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `class`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "class", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/operating_budget_fy_2017_proposed/operating_budget_fy_2017_proposed.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`operating_budget_fy_2017_proposed.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-operating-budget/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
