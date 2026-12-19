# AGENTS.md — Campaign Finance: Balances

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the balances table.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_balances/campfin_balances.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`campfin_balances.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
