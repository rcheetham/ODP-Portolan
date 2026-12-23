# AGENTS.md — Riparian Forest Buffers, SE Pennsylvania (2000)

Guidance for AI agents and LLMs working with this collection.

## Overview

Areas of stream bank sections (including main stem, tributaries and small head water streams) lacking a riparian buffer, or vegetated strip that protects from the impact of adjacent land uses.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/riparian_buffers_se_pa_2000/riparian_buffers_se_pa_2000.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `STATUS` — one of `one`, `both` or `partial`. `one` is most rows.
- `LENGTH` — from `0` to `13127.2`.
- `SHAPE__SdeLength__` — from `0` to `0.0431775`.
- `ID` — `0` on every row.
- `Shape` — null on every row.
- `SHAPE__LEN`, `Shape_Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

PASDA defines `STATUS` as "Lacking Forest Buffer - defined as stream bank lacking 50' wide forest". It does not define the values `both`, `one` and `partial`.
PASDA leaves `ID` and `LENGTH` undefined.
The geometry is linestring or multilinestring.
Some rows have no geometry.

## Example queries

Rows per `STATUS`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "STATUS", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/riparian_buffers_se_pa_2000/riparian_buffers_se_pa_2000.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/riparian_buffers_se_pa_2000/riparian_buffers_se_pa_2000.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`riparian_buffers_se_pa_2000.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/riparian-buffers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
