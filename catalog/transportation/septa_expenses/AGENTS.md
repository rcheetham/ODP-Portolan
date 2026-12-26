# AGENTS.md — SEPTA Detail of Expenses

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA expenses by division and department, split into labor and fringe and material and services. Amounts are in thousands of dollars.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_expenses/septa_expenses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

SEPTA publishes no field definitions beyond the column names. Each note is
measured from the file. Amounts are in thousands of dollars, as the column
names state.

- `Type`, `Fiscal_Year` — `Actual` for 2022 and 2023, and `Budgeted` for 2023
  and 2024. Filter on both, so that actual and budgeted amounts are not added
  together.
- `Allocation_Method` — `Departmental`, `Non-Departmental` or `Other`.
- `Division`, `Department` — only the `Operations` division has a
  `Department`. In the other divisions, a row is the whole division.
- `Labor_and_Fringe__in__000s_`, `Material_and_Services__in__000s` — the two
  parts of each expense. Some amounts are negative.
- `Notes` — null on every row.
- `ObjectId` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- Some `Division` values start with two spaces, so `Fuel` and `  Fuel` are two
  values. Use `trim("Division")` before you group.
- The table has no geometry.

## Example queries

Labor and material expenses by type and fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "Type", "Fiscal_Year",
       sum("Labor_and_Fringe__in__000s_") AS labor_000s,
       sum("Material_and_Services__in__000s") AS material_000s
FROM read_parquet(getvariable('base') || '/transportation/septa_expenses/septa_expenses.parquet')
GROUP BY 1, 2 ORDER BY 2, 1;
```

The actual 2023 expenses of each division:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trim("Division") AS division,
       sum("Labor_and_Fringe__in__000s_" + "Material_and_Services__in__000s") AS total_000s
FROM read_parquet(getvariable('base') || '/transportation/septa_expenses/septa_expenses.parquet')
WHERE "Type" = 'Actual' AND "Fiscal_Year" = 2023
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`septa_expenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-finances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
