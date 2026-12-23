# AGENTS.md — PA Traffic Counts

Guidance for AI agents and LLMs working with this collection.

## Overview

Traffic volumes; measured and calculated amounts of vehicle traffic that travel the sections of road.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_traffic_counts/pa_traffic_counts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ST_RT_NO` — such as `0030`, `0006` or `0011`.
- `CTY_CODE` — such as `02`, `46` or `09`.
- `DISTRICT_N` — such as `06`, `08` or `11`.
- `JURIS` — such as `4`, `1` or `3`. `4` is most rows.
- `SEG_BGN` — such as `0010`, `0020` or `0030`. `0010` is most rows.
- `OFFSET_BGN` — from `0` to `4496`.
- `SEG_END` — such as `0010`, `0020` or `0030`.
- `OFFSET_END` — from `0` to `9999`.
- `SEG_PT_BGN` — such as `00100000`, `00200000` or `00300000`. `00100000` is most rows.
- `SEG_PT_END` — such as `00100316`, `00100264` or `00200000`.
- `SEG_LNGTH_` — from `1` to `131808`.
- `SEQ_NO` — from `1` to `48`.
- `CUR_AADT` — from `0` to `245181`.
- `ADTT_CUR` — from `0` to `13034`.
- `TRK_PCT` — from `0` to `97`.
- `WKDY_TRK_C` — from `0` to `16684`.
- `ADLR_TRK_C` — from `0` to `286990`.
- `ADLF_TRK_C` — from `0` to `267923`.
- `BASE_YR_CL` — from `0` to `2026`.
- `BASE_ADT` — from `0` to `114000`.
- `ADTT_BASE` — from `0` to `13034`.
- `WKDY_TRK_B` — from `0` to `16684`.
- `ADLR_TRK_B` — from `0` to `19222`.
- `ADLF_TRK_B` — from `0` to `12231`.
- `BASE_ADT_Y` — from `0` to `2026`.
- `DLY_VMT` — from `0` to `1244539`.
- `DLY_TRK_VM` — from `0` to `84357`.
- `K_FACTOR` — from `0` to `50`.
- `D_FACTOR` — from `0` to `100`.
- `T_FACTOR` — from `0` to `92`.
- `VOL_CNT_KE` — such as `06042200300397` or `31200902800000`.
- `VOL_CNT_DA` — such as `20241212`, `20251212` or `20260630`. `20241212` is most rows.
- `RAW_CNT_HI` — such as `0000000`, `2025037` or `2022146`. `0000000` is most rows.
- `TRAFF_PATT` — such as `12`, `11` or `05`.
- `DUR_CLS_CN` — such as `24`, `6` or `23`. `24` is most rows.
- `TYPE_OF_CN` — such as `5`, `3` or `2`. `5` is most rows.
- `DIR_IND` — such as `B`, `O` or `N`. `B` is most rows.
- `NLF_ID` — from `-1` to `725929`.
- `SIDE_IND` — one of `1` or `2`. `1` is most rows.
- `NLF_CNTL_B` — from `0` to `263114`.
- `NLF_CNTL_E` — from `1` to `263265`.
- `CUM_OFFSET` — from `0` to `1862714`.
- `CUM_OFFS_1` — from `1` to `1889212`.
- `RECORD_UPD` — such as `20260222`, `20251005` or `20260104`. `20260222` is most rows.
- `MSLINK` — from `0` to `195266`.
- `GIS_UPDATE` — from 2019 to 2026. Null on some rows.
- `GIS_GEOMET` — in 2026 on every row.
- `GPID` — unique on every row, such as `1`.
- `RMSTRAFFIC` — unique on every row, such as `01001500100000003019831`.
- `MAPID`, `LEN` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `Shape_Length`, `Shape_Leng` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
`JURIS` is `4` on most rows, so most rows are not state roads. Only a minority of rows match a `pa_state_roads` segment on `CTY_CODE`, `ST_RT_NO` and `SEG_BGN`.
The geometry is linestring or multilinestring.
Some rows have no geometry.

## Example queries

Rows per `JURIS`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "JURIS", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_traffic_counts/pa_traffic_counts.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_traffic_counts/pa_traffic_counts.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_traffic_counts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-traffic-counts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
