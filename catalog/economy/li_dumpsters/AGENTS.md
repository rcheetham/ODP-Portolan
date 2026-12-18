# AGENTS.md — Licenses and Inspections Dumpsters

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains tabular data about dumpsters that are serviced by a licensed business. Dumpsters in this dataset can be joined to dumpster business licenses to obtain the approximate locations of dumpsters.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_dumpsters/li_dumpsters.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_dumpsters.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-dumpsters/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
