# AGENTS.md — PPR Playstreets Locations (street segments)

Guidance for AI agents and LLMs working with this collection.

## Overview

The streets involved in the PPR Playstreets Program. This program closes designated streets to traffic so that kids have a safe place to play when school is out. This collection mirrors the `ppr_play_streets_centerline` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/ppr_playstreets_centerline/ppr_playstreets_centerline.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one block closed to traffic for the summer Playstreets program in a year.

- `street_name` — such as `N MARSHALL ST`, `N FRANKLIN ST` or `N DARIEN ST`.
- `street_code` — from `11080` to `89110`.
- `block_name` — such as `2300 Block of W ATLANTIC ST`, `3200 Block of CLIFFORD ST` or `1200 Block of E DURHAM ST`.
- `zip_code` — such as `19132`, `19140` or `19121`.
- `year` — such as `2017`, `2018` or `2019`.
- `date_time` — from 2017 to 2026.
- `comments` — such as `Split Block` or `0-99 Street Range`. `Split Block` is most rows. Null on most rows.
- `data_source` — such as `2017 Playstreets Program`, `2018 Playstreets Program` or `2019 Playstreets Program`.
- `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring or multilinestring.

## Example queries

Rows per `year`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "year", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/ppr_playstreets_centerline/ppr_playstreets_centerline.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/ppr_playstreets_centerline/ppr_playstreets_centerline.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`ppr_playstreets_centerline.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-playstreets-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
