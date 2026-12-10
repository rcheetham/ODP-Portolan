# AGENTS.md — City Landmarks (aliases)

Guidance for AI agents and LLMs working with this collection.

## Overview

Other names for the City landmarks, such as vanity names. A table without geometry.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/landmark_alias/landmark_alias.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`landmark_alias.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/city-landmarks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
