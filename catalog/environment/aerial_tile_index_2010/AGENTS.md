# AGENTS.md — Aerial Photography (imagery) (2010 tile index)

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes aerial photography of the City of Philadelphia. This collection mirrors the `Tile_Index_2010` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/aerial_tile_index_2010/aerial_tile_index_2010.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is the footprint of one tile of the aerial photography of that year. The imagery itself is not in this collection. `NAME` is the tile name.

- `NAME` — unique on every row, such as `PAPHIL26575E1981N`.
- `HIGHPS` — one of `0.32` or `1.28`. `0.32` is most rows.
- `CENTERX` — from `2658700` to `2752300`.
- `CENTERY` — from `199300` to `307300`.
- `ITEMTS` — from `42247.7` to `42247.7`.
- `URIHASH` — unique on every row, such as `0013A7939DD7FCFAB8AA936C2CEC4CBE`.
- `MINPS`, `MAXPS`, `LOWPS`, `CATEGORY`, `TAG`, `GROUPNAME`, `PRODUCTNAM`, `ZORDER`, `TYPEID` — each holds one value on every row, so they carry no information.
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

SELECT "NAME", "HIGHPS", "CENTERX", "CENTERY", "ITEMTS"
FROM read_parquet(getvariable('base') || '/environment/aerial_tile_index_2010/aerial_tile_index_2010.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`aerial_tile_index_2010.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/aerial-photography/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
