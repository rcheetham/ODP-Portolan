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

## Versions

`septa_expenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-finances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
