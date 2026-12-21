# AGENTS.md — ARCHIVED: Valet Parking Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Data is from 2015 and does not currently receive any updates.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/valet_parking_locations/valet_parking_locations.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`valet_parking_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/archived-valet-parking-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
