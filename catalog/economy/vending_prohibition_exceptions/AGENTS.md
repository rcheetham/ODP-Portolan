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

## Schema & field notes

- `stname`, `name` — the street or intersection, such as `COTTMAN AVE` or `LINDBERGH BLVD AND 84TH ST`.
- `st_type` — `AVE` or `INTERSECTION`.
- `st_side` — the side or corner where vending is allowed.
- `code_ref`, `code_section_link` — the code section and a link to it.
- `area_1`, `remarks` — the limits of the exception in words.
- `cross_ref` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT stname, st_side, code_ref, remarks
FROM read_parquet(getvariable('base') || '/economy/vending_prohibition_exceptions/vending_prohibition_exceptions.parquet');
```

## Versions

`vending_prohibition_exceptions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vending-prohibition-exceptions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
