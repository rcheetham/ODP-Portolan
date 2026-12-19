# AGENTS.md — Big Belly Trash Bin Usage

Guidance for AI agents and LLMs working with this collection.

## Overview

Readings from the City's Big Belly trash bins. Each row has a bin serial number, a stream type, a timestamp and a fill level. The source page does not describe the data.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/big_belly_trash_bin_usage/big_belly_trash_bin_usage.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`big_belly_trash_bin_usage.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/big-belly-trash-bin-usage/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
