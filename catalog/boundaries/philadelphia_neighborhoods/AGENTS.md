# AGENTS.md — Philadelphia Neighborhoods

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset includes neighborhood boundaries for 150+ neighborhoods in Philadelphia. The data was gathered from a mix of publicly available maps, including from the City of Philadelphia, the City Archives, the Philadelphia Inquirer, and user feedback.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/philadelphia_neighborhoods/philadelphia_neighborhoods.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one neighborhood boundary. `LISTNAME` and `MAPNAME` are display names, and `NAME` is the upper-case key. The boundaries are informal and come from OpenDataPhilly, not from a City agency.

- `NAME` — unique on every row, such as `ACADEMY_GARDENS`.
- `LISTNAME` — unique on every row, such as `Academy Gardens`.
- `MAPNAME` — unique on every row, such as `Academy Gardens`.
- `Shape_Leng`, `Shape_Area` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.

## Data quality & usage notes

The geometry is multipolygon.

## Example queries

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "NAME", "LISTNAME"
FROM read_parquet(getvariable('base') || '/boundaries/philadelphia_neighborhoods/philadelphia_neighborhoods.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`philadelphia_neighborhoods.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-neighborhoods/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
