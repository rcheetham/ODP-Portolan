# AGENTS.md — PWD Sewersheds

Guidance for AI agents and LLMs working with this collection.

## Overview

A sewershed is the area of land where all the sewers flow to a single end point, in most cases it is a regulator/permitted outfall, but in cases when the flow can be split between multiple regulators/permitted outfalls, the area above the point of split is treated as a separate sewershed.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_sewersheds/pwd_sewersheds.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one sewershed, the area whose sewers flow to one end point. In most cases the end point is a regulator or a permitted outfall.

- `cso_outfalls` — the outfall code, such as `S45`, or several joined with `_`, such as `D45_D47`. It is unique.

## Example queries

The sewershed at City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT cso_outfalls
FROM read_parquet(getvariable('base') || '/environment/pwd_sewersheds/pwd_sewersheds.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pwd_sewersheds.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-sewersheds/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
