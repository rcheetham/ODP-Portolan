# AGENTS.md — PA State Roads (Administrative)

Guidance for AI agents and LLMs working with this collection.

## Overview

State-owned and maintained public roads within Pennsylvania as extracted from the PENNDOT Roadway Management System (RMS). Includes fields describing pavement type, traffic volumes and other information.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_state_roads_administrative/pa_state_roads_administrative.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `CTY_CODE` — such as `02`, `46` or `64`.
- `DISTRICT_N` — such as `06`, `08` or `05`.
- `JURIS` — such as `4`, `1` or `3`. `4` is most rows.
- `SEG_BGN` — such as `0010`, `0020` or `0030`. `0010` is most rows.
- `OFFSET_BGN` — from `0` to `5806`.
- `SEG_END` — such as `0010`, `0020` or `0030`.
- `OFFSET_END` — from `0` to `9999`.
- `SEG_LNGTH_` — from `1` to `219324`.
- `SEG_PT_BGN` — such as `00100000`, `00200000` or `00300000`. `00100000` is most rows.
- `SEG_PT_END` — such as `00100316`, `00100264` or `00100369`.
- `SEQ_NO` — from `1` to `125`.
- `MAINT_FUNC` — such as `D` or `C`.
- `POST_BOND_` — such as `P` or `B`.
- `FED_AID_SY` — one of `0`, `2` or `1`. `0` is most rows.
- `FED_AID_UR` — such as `4`, `1` or `2`.
- `FUNC_CLS` — such as `19`, `09` or `17`. `19` is most rows.
- `FED_ID` — such as `Z001` or `002Z`.
- `FED_AID__1` — such as `0`, `1` or `8`. `0` is most rows.
- `NLF_ID` — from `-1` to `725929`.
- `SIDE_IND` — one of `1` or `2`. `1` is most rows.
- `NLF_CNTL_B` — from `0` to `261133`.
- `NLF_CNTL_E` — from `1` to `263265`.
- `CUM_OFFSET` — from `0` to `1833475`.
- `CUM_OFFS_1` — from `1` to `1889212`.
- `RECORD_UPD` — such as `20210502`, `20250919` or `20210718`.
- `FIPS_AREA_` — such as `00000`, `69076` or `69697`.
- `FHWA_FUNC_` — such as `7`, `5` or `4`. `7` is most rows.
- `MSLINK` — from `0` to `136213`.
- `GIS_UPDATE` — from 2018 to 2026. Null on some rows.
- `GIS_GEOMET` — in 2026 on every row.
- `GPID` — unique on every row, such as `1`.
- `ST_RT_NO` — such as `0006`, `0030` or `0422`.
- `STAA` — such as `NO`.
- `MAPID`, `LEN` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `Shape_Length`, `Shape_Leng` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
The geometry is linestring or multilinestring.
Some rows have no geometry.

## Example queries

Rows per `FHWA_FUNC_`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "FHWA_FUNC_", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_state_roads_administrative/pa_state_roads_administrative.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_state_roads_administrative/pa_state_roads_administrative.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_state_roads_administrative.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-state-roads/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
