# AGENTS.md — SEPTA Financial Projections (FY24 to FY29)

Guidance for AI agents and LLMs working with this collection.

## Overview

High-level revenue, expense, and subsidy budgets and projections for SEPTA, fiscal year 2024 through fiscal year 2029. Amounts are in thousands of dollars.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_financial_projections/septa_financial_projections.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

SEPTA publishes no field definitions beyond the column names. Each note is
measured from the file. Amounts are in thousands of dollars, as the column
names state.

- `Type`, `Fiscal_Year` — `Budget` for 2024, and `Projection` for 2025 to 2029.
  One row of 2019 is `Actual`.
- `Category` — `Expenses`, `Revenue` or `Subsidies`.
- `Item` — the line, such as `FUEL` or `PASSENGER REVENUE`. Most values have
  leading and trailing spaces. Use `trim("Item")`.
- `Amount__in__000s_` — the amount, in thousands of dollars.
- `Notes` — two notes: `LAST OF FEDERAL COVID RELIEF` and
  `STRUCTURAL DEFICITS OF $238M-$267M PER YEAR`.
- `ObjectId` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- The `Revenue` category includes a `TOTAL OPERATING REVENUE` line. Leave it
  out when you add the revenue lines.
- The table has no geometry.

## Example queries

Expenses, revenue and subsidies by fiscal year, without the revenue total:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "Fiscal_Year", "Type", "Category", sum("Amount__in__000s_") AS amount_000s
FROM read_parquet(getvariable('base') || '/transportation/septa_financial_projections/septa_financial_projections.parquet')
WHERE trim("Item") <> 'TOTAL OPERATING REVENUE'
GROUP BY 1, 2, 3 ORDER BY 1, 3;
```

## Versions

`septa_financial_projections.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-finances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
