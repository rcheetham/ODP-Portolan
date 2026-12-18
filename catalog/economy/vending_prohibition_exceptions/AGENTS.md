# AGENTS.md — Vending Prohibition Exceptions

Guidance for AI agents and LLMs working with this collection.

## Overview

A layer providing exceptions to the vending prohibition streets layer as indicated by the City of Philadelphia's legislative process. Features represent streets or intersections whereby the City has made exceptions to certain or all vending restrictions.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/vending_prohibition_exceptions/vending_prohibition_exceptions.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`vending_prohibition_exceptions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vending-prohibition-exceptions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
