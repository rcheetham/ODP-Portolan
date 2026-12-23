# AGENTS.md — PA At-Grade Intersections

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of Pennsylvania At-Grade Intersections as maintained by the PA Dept of Transportation.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_at_grade_intersections/pa_at_grade_intersections.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `CTY_CODE` — such as `02`, `64` or `67`.
- `DISTRICT_N` — such as `06`, `08` or `05`.
- `SEG_NO` — such as `0010`, `0020` or `0030`.
- `SEG_OFFSET` — from `0` to `6190`.
- `SEG_PT` — such as `00100000`, `00200000` or `00300000`.
- `CTY_IXN` — such as `02`, `64` or `67`.
- `ST_RT_IXN` — such as `0000`, `0030` or `0022`. `0000` is most rows.
- `SEG_IXN` — such as `0000`, `0010` or `0020`. `0000` is most rows.
- `OFFSET_IXN` — from `0` to `5660`.
- `STREET_NAM` — such as `MAIN ST`, `RAMP A RD` or `RAMP B RD`.
- `SEQ_NO` — such as `1`, `2` or `3`. `1` is most rows.
- `INTERSECT_` — such as `TRIGHT`, `TLEFT` or `CROSS`.
- `NLF_ID` — from `-1` to `725929`.
- `SIDE_IND` — one of `1` or `2`. `1` is most rows.
- `NLF_CNTL` — from `0` to `263265`.
- `CUM_OFFSET` — from `0` to `320557`.
- `RECORD_UPD` — such as `20050102`, `20220619` or `20190708`.
- `STREET_N_1` — such as `MAIN ST`, `LINCOLN HW` or `MARKET ST`.
- `MUNICIPAL_` — from `0` to `501`.
- `MSLINK` — from `0` to `328223`.
- `GIS_UPDATE` — from 2018 to 2026. Null on most rows.
- `GIS_GEOMET` — in 2026 on every row.
- `GPID` — unique on every row, such as `1`.
- `NODE_ID` — such as `4601292`, `0400073` or `0700233`.
- `ST_RT_NO` — such as `0030`, `0011` or `1001`.
- `JURIS`, `MAPID` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
The geometry is point.
Some rows have no geometry.

## Example queries

Rows per `DISTRICT_N`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "DISTRICT_N", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_at_grade_intersections/pa_at_grade_intersections.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_at_grade_intersections/pa_at_grade_intersections.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_at_grade_intersections.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-at-grade-intersections/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
