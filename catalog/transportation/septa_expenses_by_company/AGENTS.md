# AGENTS.md — SEPTA Detail of Expenses by Company

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA expenses by major category for each operating company, used to observe major trends. Amounts are in thousands of dollars.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_expenses_by_company/septa_expenses_by_company.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

SEPTA publishes no field definitions beyond the column names. Each note is
measured from the file. Amounts are in thousands of dollars, as the column
names state.

- `Type` — `Budgeted` on every row. `Fiscal_Year` is 2023 or 2024.
- `Allocation_Method`, `Division`, `Department` — as in
  [septa_expenses](../septa_expenses/AGENTS.md). Only `Operations` has a
  `Department`.
- `Headquarters__in__000s_`, `City_Transit__in__000s_`, `Victory__in__000s_`,
  `Frontier__in__000s_`, `Regional_Rail__in__000s_` — the amount for each SEPTA
  operating company.
- `ObjectId` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- In each fiscal year, the `Headquarters__in__000s_` column sums to zero. The
  `Headquarters Allocation` division moves the headquarters costs to the
  operating companies.
- The table has no geometry.

## Example queries

The budget of each operating company by fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "Fiscal_Year", sum("City_Transit__in__000s_") AS city_transit,
       sum("Victory__in__000s_") AS victory, sum("Frontier__in__000s_") AS frontier,
       sum("Regional_Rail__in__000s_") AS regional_rail
FROM read_parquet(getvariable('base') || '/transportation/septa_expenses_by_company/septa_expenses_by_company.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`septa_expenses_by_company.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-finances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
