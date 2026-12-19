# AGENTS.md — Big Belly Trash Bin Usage

Guidance for AI agents and LLMs working with this collection.

## Overview

Collections of the City's BigBelly trash bins from January 1 to June 17, 2014. Each row has a bin serial number, a stream type, a collection timestamp, and the fill level when the bin was collected. The City metadata catalog also lists latitude and longitude columns. The Carto table does not have them, and its geometry is empty, so the rows have no location.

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
