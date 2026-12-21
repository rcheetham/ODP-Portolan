# AGENTS.md — Retrofitted Homes

Guidance for AI agents and LLMs working with this collection.

## Overview

Homes retrofitted under a City program. The OpenDataPhilly record gives no other description.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/retrofitted_homes/retrofitted_homes.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row counts the homes retrofitted in one year.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `retrofitted_homes` — unique on every row, such as `550`.
- `year` — unique on every row, such as `2009`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

## Versions

`retrofitted_homes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/retrofitted-homes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
