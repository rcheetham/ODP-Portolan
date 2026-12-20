# AGENTS.md — ARCHIVED: 2007-2015 Litter Index (2007 to 2014)

Guidance for AI agents and LLMs working with this collection.

## Overview

The datasets below have been archived and will not receive further updates, but remain available for reference. The up-to-date and more comprehensive Litter Index is available here and will be updated annually going forward. This collection mirrors the `Litter_Index_before_2015` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/litter_index_2007_2014/litter_index_2007_2014.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

The litter index scores each block from 1, little litter, to 4, much litter.

- `PD_DAY` — such as `2-THU`, `25-TUE` or `35-THU`.
- `PD` — from `0` to `39`.
- `COLLDAY` — such as `WED`, `TUE` or `THU`.
- `DIST_NUM` — from `1` to `39`. Null on some rows.
- `SCORE1207` — from `1` to `3.4`. Null on some rows.
- `SCORE0308` — from `1` to `3.9`. Null on some rows.
- `SCORE0708` — from `1` to `3.9`. Null on some rows.
- `SCORE1108` — from `1.1` to `3.4`. Null on some rows.
- `SCORE0309` — from `1` to `3.6`. Null on some rows.
- `SCORE1009` — from `1.1` to `3.6`. Null on some rows.
- `SCORE0410` — from `1.1` to `3.6`. Null on some rows.
- `SCORE0311` — from `1` to `3.4`. Null on some rows.
- `SCORE1011` — from `1` to `3.8`. Null on some rows.
- `SCORE0412` — from `1.1` to `2.8`. Null on some rows.
- `SCORE1012_PARTIAL` — such as `0`, `1` or `1.1`. `0` is most rows. Null on some rows.
- `SCORE1112` — from `1` to `2.4`. Null on some rows.
- `SCORE0913` — from `1.04` to `3.13`. Null on some rows.
- `SCORE0614` — from `1` to `3.1`. Null on some rows.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

Rows per `COLLDAY`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "COLLDAY", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/litter_index_2007_2014/litter_index_2007_2014.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "PD_DAY", "PD", "COLLDAY", "DIST_NUM", "SCORE1207", "SCORE0308", "SCORE0708", "SCORE1108", "SCORE0309", "SCORE1009", "SCORE0410", "SCORE0311", "SCORE1011", "SCORE0412", "SCORE1012_PARTIAL"
FROM read_parquet(getvariable('base') || '/environment/litter_index_2007_2014/litter_index_2007_2014.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`litter_index_2007_2014.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/archived-2007-2015-litter-index/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
