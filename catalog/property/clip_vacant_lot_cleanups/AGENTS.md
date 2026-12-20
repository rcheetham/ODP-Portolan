# AGENTS.md — Vacant Lot Cleanups

Guidance for AI agents and LLMs working with this collection.

## Overview

Dates and locations of when lots were cleaned (removing weeds, debris, etc.) through the City of Philadelphia's Community Life Improvement Program.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/clip_vacant_lot_cleanups/clip_vacant_lot_cleanups.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one hexagon of an H3 grid at resolution 9. `grid_id` is the H3 cell id. The count column is the number of events in the cell.

- `grid_id` — unique on every row, such as `892a1340217ffff`.
- `unique_count` — from `1` to `70`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/property/clip_vacant_lot_cleanups/clip_vacant_lot_cleanups.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`clip_vacant_lot_cleanups.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vacant-lot-cleanups/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
