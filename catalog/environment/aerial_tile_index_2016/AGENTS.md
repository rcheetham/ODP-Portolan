# AGENTS.md — Aerial Photography (imagery) (2016 tile index)

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes aerial photography of the City of Philadelphia. This collection mirrors the `Tile_Index_2016_3in` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/aerial_tile_index_2016/aerial_tile_index_2016.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is the footprint of one tile of the aerial photography of that year. The imagery itself is not in this collection. `NAME` is the tile name.

- `NAME` — such as `PAPHIL008024OrthoSectorTile1`, `PAPHIL008024OrthoSectorTile2` or `PAPHIL008024OrthoSectorTile3`.
- `MAXPS` — one of `1` or `10`. `1` is most rows.
- `HIGHPS` — one of `0.25` or `1`. `0.25` is most rows.
- `CENTERX` — from `2658928` to `2751477`.
- `CENTERY` — from `200797` to `307207`.
- `TYPEID` — one of `1` or `4`. `1` is most rows.
- `ITEMTS` — from `42831.6` to `42831.7`.
- `URIHASH` — such as `163B08D94A0DFE23F760540A0B5BB319`, `1EB486951AE73E2A6440AF13FA7C85F9` or `25942AC2F72485F3EE87BFD8F8F6AA4C`.
- `URL` — 
- `MINPS`, `LOWPS`, `CATEGORY`, `TAG`, `GROUPNAME`, `PRODUCTNAM`, `ZORDER`, `NAV_SOURCE` — each holds one value on every row, so they carry no information.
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

SELECT "NAME", "MAXPS", "HIGHPS", "CENTERX", "CENTERY", "TYPEID", "ITEMTS", "URIHASH"
FROM read_parquet(getvariable('base') || '/environment/aerial_tile_index_2016/aerial_tile_index_2016.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`aerial_tile_index_2016.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/aerial-photography/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
