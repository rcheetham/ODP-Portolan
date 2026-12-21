# AGENTS.md — City Operating Budget (FY2015 Current Estimate)

Guidance for AI agents and LLMs working with this collection.

## Overview

Proposed, adopted, and estimated operating budgets for City of Philadelphia government. The City's Fiscal Year begins July 1st and ends June 30th. This collection mirrors the `operating_budget_fy_2015_current_estimate` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/operating_budget_fy_2015_current_estimate/operating_budget_fy_2015_current_estimate.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`operating_budget_fy_2015_current_estimate.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-operating-budget/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
