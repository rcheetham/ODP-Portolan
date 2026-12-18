# AGENTS.md — Wire Waste Baskets (Trash Bins)

Guidance for AI agents and LLMs working with this collection.

## Overview

Non Big Belly waste baskets maintained/collected by the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/wire_baskets/wire_baskets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one wire trash basket.

- `address` — the location, such as `4300 Kensington Ave.`. Some locations have more than one basket.
- `cornerside` — the corner, such as `NW` or `SE`. Null on most rows.

## Data quality & usage notes

Many `address` values equal a `description` in `big_belly_baskets`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT cornerside, count(*) AS baskets
FROM read_parquet(getvariable('base') || '/environment/wire_baskets/wire_baskets.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`wire_baskets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/wire-waste-baskets-trash-bins/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
