# AGENTS.md — City-Registered Local Businesses

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia gives preference to certified local businesses through its Local Business Entity program. This dataset provides a list of currently certified local businesses registered with the City of Philadelphia.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/registered_local_businesses/registered_local_businesses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`registered_local_businesses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-registered-local-businesses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
