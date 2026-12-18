# AGENTS.md — Street Place Names

Guidance for AI agents and LLMs working with this collection.

## Overview

A listing of "places" and their corresponding addresses to be used for geocoding.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_place_names/street_place_names.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`street_place_names.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/street-place-names/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
