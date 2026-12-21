# AGENTS.md — City Operating Budget (FY2016 Adopted)

Guidance for AI agents and LLMs working with this collection.

## Overview

Proposed, adopted, and estimated operating budgets for City of Philadelphia government. The City's Fiscal Year begins July 1st and ends June 30th. This collection mirrors the `operating_budget_fy_2016_adopted` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/operating_budget_fy_2016_adopted/operating_budget_fy_2016_adopted.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one budget line: an amount for one department, fund and class of spending. `total` is in dollars. The City's fiscal year runs from July 1 to June 30. `minor_class` breaks each `class` into finer lines.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `minor_class_id` — from `100` to `999`.
- `class_id` — such as `2`, `3` or `1`.
- `total` — from `5` to `949700800`.
- `minor_class` — such as `Perm Full Time-civilian`, `Professional Consult/spec Services` or `Office Materials and Supplies`.
- `class` — such as `Purchase of Services`, `Materials and Supplies` or `Personal Services`.
- `department` — such as `Fleet Management`, `Commerce` or `Human Services`.
- `fund` — such as `General Operating Fund`, `Water Operating Fund` or `Grants Revenue Fund`. `General Operating Fund` is most rows.
- `fiscal_year` — `2016` on every row.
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
FROM read_parquet(getvariable('base') || '/economy/operating_budget_fy_2016_adopted/operating_budget_fy_2016_adopted.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`operating_budget_fy_2016_adopted.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-operating-budget/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
