# AGENTS.md — Courts

Guidance for AI agents and LLMs working with this collection.

## Overview

Point data of all First Judicial District of PA courts. Aside from the courts and locations, a main telephone number was added for each court.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/courts/courts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `NAME` — the court building or division, such as `Arbitration Center`.
- `ADDRESS` — the street address and the ZIP Code in one text value, such as `1501 ARCH ST, 19102`.
- `TELEPHONE_` — the phone number.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT NAME, ADDRESS, TELEPHONE_
FROM read_parquet(getvariable('base') || '/public_safety/courts/courts.parquet')
ORDER BY 1;
```

## Versions

`courts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/courts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
