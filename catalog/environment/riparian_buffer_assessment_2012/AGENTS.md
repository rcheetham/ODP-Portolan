# AGENTS.md — Riparian Forest Buffer Assessment (2012)

Guidance for AI agents and LLMs working with this collection.

## Overview

Areas of stream bank sections (including main stem, tributaries and small head water streams) lacking a riparian buffer, or vegetated strip that protects from the impact of adjacent land uses.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/riparian_buffer_assessment_2012/riparian_buffer_assessment_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Stream_Typ` — such as `2`, `1` or `0`.
- `Miles` — from `4.75125e-05` to `2.35348`.
- `Feet` — from `0.250866` to `12426.4`.
- `Shape` — null on every row.
- `Shape_Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

PASDA defines `Stream_Typ` as "Stream Classification", `Feet` as "Length of Segment (feet)", and `Miles` as "Length of Segment (Miles)". It does not define the `Stream_Typ` codes.
The geometry is linestring or multilinestring.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/riparian_buffer_assessment_2012/riparian_buffer_assessment_2012.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`riparian_buffer_assessment_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/riparian-buffers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
