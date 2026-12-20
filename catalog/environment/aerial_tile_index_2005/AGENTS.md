# AGENTS.md — Aerial Photography (imagery) (2005 tile index)

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes aerial photography of the City of Philadelphia. This collection mirrors the `Tile_Index_2005` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/aerial_tile_index_2005/aerial_tile_index_2005.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is the footprint of one tile of the aerial photography of that year. The imagery itself is not in this collection. `NAME` is the tile name.

- `NAME` — unique on every row, such as `PA_X28_Y070`.
- `MAXPS` — one of `3` or `1`. `3` is most rows.
- `LOWPS` — one of `1` or `0.304801`. `1` is most rows.
- `HIGHPS` — one of `1` or `0.304801`. `1` is most rows.
- `CENTERX` — such as `2672843`, `2681588` or `2690332`.
- `CENTERY` — from `63544.1` to `304522`.
- `ITEMTS` — from `42242.6` to `42242.6`.
- `URIHASH` — unique on every row, such as `02ED42FA2C3565BD38585B2280CD04E3`.
- `MINPS`, `CATEGORY`, `TAG`, `GROUPNAME`, `PRODUCTNAM`, `ZORDER`, `TYPEID` — each holds one value on every row, so they carry no information.
- `SHAPE_LENG`, `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

`CENTERX` and `CENTERY` are projected coordinates, not longitude and latitude. `ITEMTS` holds one value on every row.

## Example queries

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "NAME", "MAXPS", "LOWPS", "HIGHPS", "CENTERX", "CENTERY", "ITEMTS"
FROM read_parquet(getvariable('base') || '/environment/aerial_tile_index_2005/aerial_tile_index_2005.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`aerial_tile_index_2005.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/aerial-photography/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
