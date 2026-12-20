# AGENTS.md — Litter Index (neighborhoods)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Litter Index is used to compare the relative cleanliness of different areas of the city of Philadelphia. This data will be updated annually. This collection mirrors the `Litter_Index_Neighborhoods` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/litter_index_neighborhoods/litter_index_neighborhoods.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

The litter index scores each block from 1, little litter, to 4, much litter.

- `division_num` — such as `0101`, `0102` or `0103`.
- `division_score` — from `1.33333` to `3.12037`. Null on some rows.
- `streets_division_score` — from `1` to `3.25`. Null on some rows.
- `blocks_averaged` — from `1` to `167`. Null on some rows.
- `year` — such as `2025`, `2023` or `2024`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "division_num", "division_score", "streets_division_score", "blocks_averaged"
FROM read_parquet(getvariable('base') || '/environment/litter_index_neighborhoods/litter_index_neighborhoods.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`litter_index_neighborhoods.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/litter-index/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
