# AGENTS.md — Metrics for Philly Stat 360

Guidance for AI agents and LLMs working with this collection.

## Overview

Aggregated data used to populate cards and charts on the Philly Stat 360 dashbaord.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/phillystat360_metrics/phillystat360_metrics.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`phillystat360_metrics.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/phillystat360-metrics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
