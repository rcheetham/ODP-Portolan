# AGENTS.md — Litter Index (blocks)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Litter Index is used to compare the relative cleanliness of different areas of the city of Philadelphia. This data will be updated annually. This collection mirrors the `Litter_Index_Blocks` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/litter_index_blocks/litter_index_blocks.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

The litter index scores each block from 1, little litter, to 4, much litter.

- `year` — such as `2018`, `2025` or `2017`.
- `seg_id` — from `100001` to `1180105`.
- `lr_hundred_block` — such as `0 S BROAD ST`, `0 LINDBERGH BLVD` or `0 ISLAND AVE`. Null on some rows.
- `hundred_block_score` — from `0` to `4`.
- `streets_hundred_block_score` — from `0` to `4`. Null on some rows.
- `street_class` — such as `4`, `5` or `3`. Null on some rows.
- `street_class_name` — such as `Collector`, `Local` or `Minor Arterial`. Null on some rows.
- `score_color` — such as `GREEN`, `YELLOW` or `ORANGE`. `GREEN` is most rows.
- `litter_type_oversized` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_vehicular` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_textile` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_construction` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_takeout_beverage` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_bottles_cans` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_furniture` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_food` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_paper_product` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_pet_waste` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_plastic_bags` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_ppe` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_food_wrappers` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_syringes` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_takeout` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_tires` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_trash_bags` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `litter_type_none` — one of `1` or `0`. `1` is most rows. Null on most rows.
- `mid_x` — from `-75.2807` to `-74.9575`.
- `mid_y` — from `39.8591` to `40.1384`.
- `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring.
Some rows have no geometry.

## Example queries

Rows per `score_color`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "score_color", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/litter_index_blocks/litter_index_blocks.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/litter_index_blocks/litter_index_blocks.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`litter_index_blocks.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/litter-index/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
