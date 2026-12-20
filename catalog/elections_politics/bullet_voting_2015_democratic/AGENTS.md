# AGENTS.md — Bullet Voting 2015: Democratic Primary

Guidance for AI agents and LLMs working with this collection.

## Overview

Each voter is allowed to select up to five candidates for City Council At-Large. When a voter chooses only one candidate, it is known as 'bullet voting'.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/bullet_voting_2015_democratic/bullet_voting_2015_democratic.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`bullet_voting_2015_democratic.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/bullet-voting-2015/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
