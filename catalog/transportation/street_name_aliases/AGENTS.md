# AGENTS.md — Street Name Alias List

Guidance for AI agents and LLMs working with this collection.

## Overview

Table to display street names which have aliased street names associated with them.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_name_aliases/street_name_aliases.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`street_name_aliases.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-name-alias-list/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
