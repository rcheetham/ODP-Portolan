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

## Schema & field notes

One row is one place name and its address. The table has no geometry.

- `alias` — the place name, such as `Tower Farm`. A few repeat.
- `address` — the address or intersection. Many names share one address.

## Data quality & usage notes

Some aliases are not clean place names, such as values that end with an address.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT address, count(*) AS names
FROM read_parquet(getvariable('base') || '/transportation/street_place_names/street_place_names.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`street_place_names.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/street-place-names/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
