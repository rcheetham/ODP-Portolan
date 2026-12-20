# AGENTS.md — Aerial Photography (imagery) (2017 tile index)

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes aerial photography of the City of Philadelphia. This collection mirrors the `Tile_Index_2017_3in` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/aerial_tile_index_2017/aerial_tile_index_2017.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is the footprint of one tile of the aerial photography of that year. The imagery itself is not in this collection. `NAME` is the tile name.

- `IMAGENAME` — unique on every row, such as `PAPHIL008023OrthoSectorTile1`.
- `SHOTDATE` — such as `2017/05/10 02:59:07`, `2017/05/10 06:13:40` or `2017/05/10 00:42:43`.
- `IMAGEROWS` — from `7231` to `7260`.
- `IMAGECOLS` — from `7253` to `7285`.
- `ULX` — from `2648292` to `2750901`.
- `ULY` — from `185720` to `9297065`.
- `URX` — from `2650254` to `92752721`.
- `URY` — from `185720` to `9303993`.
- `LRX` — from `2650109` to `92751884`.
- `LRY` — from `183912` to `9303993`.
- `LLX` — from `2650254` to `92750901`.
- `LLY` — from `183912` to `9296902`.
- `URL` — unique on every row.
- `IMAGEPATH`, `IMAGEEXT`, `SHOTLEVEL`, `SHOTTYPE`, `SHOTORIENT`, `GSD` — each holds one value on every row, so they carry no information.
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

SELECT "IMAGENAME", "SHOTDATE", "IMAGEROWS", "IMAGECOLS", "ULX", "ULY", "URX", "URY", "LRX", "LRY", "LLX", "LLY"
FROM read_parquet(getvariable('base') || '/environment/aerial_tile_index_2017/aerial_tile_index_2017.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`aerial_tile_index_2017.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/aerial-photography/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
