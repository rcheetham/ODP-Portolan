# AGENTS.md — SEPTA Average Daily Ridership by Route

Guidance for AI agents and LLMs working with this collection.

## Overview

Average daily weekday unlinked passenger trips for each SEPTA route, by month. SEPTA states that it "does not include Regional Rail, Heavy Rail (BSL, MFL, NHSL), or CCT data".

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_ridership_by_route/septa_ridership_by_route.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`septa_ridership_by_route.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every six months ([source](https://opendataphilly.org/datasets/septa-ridership-statistics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
