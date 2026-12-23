# AGENTS.md — PA Railroad Crossings

Guidance for AI agents and LLMs working with this collection.

## Overview

Pennsylvania Railroad Crossing Points of Intersection.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_railroad_crossings/pa_railroad_crossings.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `CTY_CODE` — such as `66`, `40` or `64`.
- `DISTRICT_N` — such as `06`, `08` or `12`.
- `SEG_NO` — such as `0010`, `0020` or `0060`.
- `SEG_OFFSET` — from `0` to `3592`.
- `SEG_PT` — such as `00200000`, `00600000` or `00300000`.
- `AAR_NO` — such as `002290*`, `264161A` or `592668Y`.
- `AAR_MI_POI` — from `0` to `676.95`.
- `RR_NAME_KE` — such as `040001`, `470002` or `020C23`.
- `TRACK_COUN` — such as `1`, `2` or `0`. `1` is most rows.
- `PROTECTION` — such as `I`, `K` or `A`.
- `RRX_WARNIN` — such as `1`, `0` or `3`. `1` is most rows.
- `SIGHT_DIST` — such as `9`, `2` or `4`.
- `AAR_DEVELO` — such as `2`, `3` or `1`.
- `AAR_SKEW` — from `0` to `90`.
- `TRACK_STAT` — such as `0`, `1` or `3`. `0` is most rows.
- `RRX_CONDIT` — such as `B`, `E` or `C`.
- `MSLINK` — from `0` to `6054`.
- `NLF_ID` — from `-1` to `673490`.
- `SIDE_IND` — one of `1` or `2`. `1` is most rows.
- `NLF_CNTL` — from `0` to `251956`.
- `CUM_OFFSET` — from `0` to `251956`.
- `RECORD_UPD` — such as `19991225`, `20190708` or `20071216`.
- `GIS_UPDATE` — from 2018 to 2026. Null on most rows.
- `GIS_GEOMET` — in 2026 on every row.
- `GPID` — unique on every row, such as `1`.
- `ST_RT_NO` — such as `1003`, `2001` or `0018`.
- `JURIS`, `MAPID` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
The geometry is point.
Some rows have no geometry.

## Example queries

Rows per `SIGHT_DIST`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "SIGHT_DIST", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_railroad_crossings/pa_railroad_crossings.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_railroad_crossings/pa_railroad_crossings.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_railroad_crossings.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-railroad-crossings/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
