# AGENTS.md — PA Bridges

Guidance for AI agents and LLMs working with this collection.

## Overview

Bridge locations within Pennsylvania.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_bridges/pa_bridges.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `CTY_CODE` — such as `02`, `46` or `64`.
- `ST_RT_NO` — such as `7935`, `7301` or `0080`.
- `SEG_NO` — such as `0010`, `0020` or `9099`.
- `OFFSET` — from `0` to `5496`.
- `DEC_LAT` — from `0` to `42.2492`.
- `DEC_LONG` — from `-80.5194` to `0`.
- `BRIDGE_ID` — such as `02710263060602`, `02710362887823` or `02710600026242`.
- `DISTRICT` — such as `06`, `08` or `02`.
- `LOCATION` — such as `UNKNOWN`, `WASHINGTON TOWNSHIP` or `FRANKLIN TOWNSHIP`.
- `OWNER` — such as `01`, `03` or `02`. `01` is most rows.
- `YEARBUILT` — from `0` to `2027`.
- `SERVTYPON` — such as `1`, `5` or `S`. `1` is most rows.
- `SERVTYPUND` — such as `5`, `1` or `0`. `5` is most rows.
- `MAINSPANS` — from `-100` to `180`.
- `APPSPANS` — from `0` to `283`.
- `SUB_AGENCY` — such as `D06`, `D08` or `D02`.
- `COVERED_BR` — such as `0` or `1`. `0` is most rows.
- `ROADWIDTH` — from `0` to `960`.
- `JURIS` — such as `1` or `4`. `1` is most rows.
- `SEG_END` — such as `0010` or `0020`.
- `OFFSET_END` — from `0` to `8780`.
- `SEG_PT_BGN` — such as `0010` or `0020`.
- `SEG_PT_END` — such as `0010` or `0020`.
- `SIDE_IND` — one of `1` or `2`. `1` is most rows.
- `NLF_ID` — from `-1` to `724113`.
- `NLF_CNTL_B` — from `-1` to `262648`.
- `NLF_CNTL_E` — from `-1` to `262711`.
- `CUM_OFFSET` — from `0` to `314837`.
- `CUM_OFFS_1` — from `0` to `314900`.
- `STATE_LOCA` — such as `S` or `L`. `S` is most rows.
- `BB_BRDGEID` — such as `N` or `000000000490003`. `N` is most rows.
- `BRIDGEMED` — such as `0` or `1`. `0` is most rows.
- `HCLRULT` — from `0` to `99.9`.
- `HCLRURT` — from `0` to `99.9`.
- `HISTSIGN` — such as `5` or `4`. `5` is most rows.
- `LFTBRNAVCL` — from `0` to `999`.
- `LFTCURBSW` — from `-32.8` to `99.9`.
- `MAXSPAN` — from `0` to `6070`.
- `NAVCNTROL` — such as `N`, `Y` or `U`. `N` is most rows.
- `NSTATECODE` — such as `-1` or `-2`.
- `STRUCT_NUM` — such as `1` or `10`.
- `SUMLANES` — from `0` to `75`.
- `DIRSUFFIX` — such as `0` or `N`. `0` is most rows.
- `FUNCCLASS` — such as `7` or `5`.
- `KIND_HWY` — such as `3` or `5`.
- `KMPOST` — from `0` to `357.7`.
- `LANES` — from `0` to `55`.
- `LEVL_SRVC` — such as `1` or `N`. `1` is most rows.
- `NHS_IND` — such as `0` or `1`. `0` is most rows.
- `TOLLFAC` — such as `N` or `1`. `N` is most rows.
- `BUS_PLAN_N` — such as `L`, `4` or `N`.
- `P3_INDICAT` — one of `F` or `T`. `F` is most rows.
- `LENGTH` — from `0` to `13915`.
- `CRGIS_SHPO` — such as `000464` or `2004RE11694`.
- `SCOUR_CRIT` — such as `D` or `B`.
- `BRIDGE_LEN` — from `0` to `13915`.
- `ROW_MODIFI` — in 2026 on every row. Null on some rows.
- `INSPKEY` — such as `0001`, `0021` or `0022`.
- `MAT_STORE_` — such as `12` or `05`. `12` is most rows.
- `BRIDGE_CAT` — such as `S`, `N` or `M`.
- `SPEC_RESTR` — such as `0` or `1`.
- `CONDITION` — such as `F`, `N` or `G`.
- `CRGIS_URL` — 
- `CONGRESS_D` — such as `15`, `14` or `9`.
- `COUNTY_MUN` — such as `67301` or `02301`.
- `HOUSE_DIST` — such as `67`, `68` or `78`.
- `SENATE_DIS` — such as `25`, `23` or `32`.
- `PLANNING_P` — such as `SPC`, `DVRPC` or `SEDA-COG`.
- `IS_STRUCTU` — one of `F` or `T`. `F` is most rows.
- `GEOM_LENGT` — from `3` to `11450`.
- `GIS_UPDATE` — in 2026 on every row.
- `GIS_GEOMET` — in 2026 on every row.
- `GPID` — unique on every row, such as `3918900`.
- `REPORTGROU` — such as `S1`, `S2` or `L2`.
- `BRKEY` — from `1` to `71714`.
- `OWNER_DESC` — such as `STATE HIGHWAY AGENCY`, `TOWN OR TOWNSHIP HIGHWAY AGENCY` or `COUNTY HIGHWAY AGENCY`. `STATE HIGHWAY AGENCY` is most rows.
- `MIN_OVER_V`, `MIN_OVER_1`, `FIPS_STATE`, `TRAFFICDIR` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
`DEC_LAT` and `DEC_LONG` are `0` on a few rows. Use the geometry for location.
`YEARBUILT` is `0` on a few rows. Treat `0` as unknown.
One row has a negative `MAINSPANS`.
Rows with `JURIS = '1'` join to `pa_state_roads` on `CTY_CODE`, `ST_RT_NO` and `SEG_NO`. Nearly all of them match.
The geometry is point.

## Example queries

Rows per `HISTSIGN`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "HISTSIGN", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_bridges/pa_bridges.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_bridges/pa_bridges.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_bridges.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-bridges/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
