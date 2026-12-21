# AGENTS.md — Retrofitted Homes

Guidance for AI agents and LLMs working with this collection.

## Overview

Homes retrofitted under a City program. The OpenDataPhilly record gives no other description.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/retrofitted_homes/retrofitted_homes.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`retrofitted_homes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/retrofitted-homes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
