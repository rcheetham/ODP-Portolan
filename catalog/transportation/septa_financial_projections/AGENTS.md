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

## Versions

`septa_financial_projections.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-finances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
