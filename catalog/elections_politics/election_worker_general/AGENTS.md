# AGENTS.md — Election Board Who Worked on Election Day

Guidance for AI agents and LLMs working with this collection.

## Overview

This data reflects which Election Board Officials worked on Election Day and received payment for their services.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_worker_general/election_worker_general.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`election_worker_general.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/election-board-who-worked-on-election-day/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
