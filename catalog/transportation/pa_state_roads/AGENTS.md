# AGENTS.md — PA State Roads

Guidance for AI agents and LLMs working with this collection.

## Overview

State-owned and maintained public roads within Pennsylvania as extracted from the PENNDOT Roadway Management System (RMS). Includes fields describing pavement type, traffic volumes and other information.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_state_roads/pa_state_roads.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `GIS_UPDATE` — from 2019 to 2026.
- `GIS_GEOMET` — in 2026 on every row.
- `GPID` — unique on every row, such as `351`.
- `CTY_CODE` — such as `02`, `36` or `66`.
- `DISTRICT_N` — such as `08`, `06` or `03`.
- `JURIS` — such as `1`, `5` or `2`. `1` is most rows.
- `SEG_NO` — such as `0010`, `0020` or `0030`.
- `SEG_LNGTH_` — from `4` to `9979`.
- `SEQ_NO` — from `1` to `670078800`.
- `SUB_ROUTE` — from `0` to `800`.
- `YR_BUILT` — from `0` to `2026`.
- `YR_RESURF` — from `0` to `2026`.
- `DIR_IND` — such as `B`, `N` or `S`. `B` is most rows.
- `FAC_TYPE` — one of `2` or `1`. `2` is most rows.
- `TOTAL_WIDT` — from `0` to `99`.
- `SURF_TYPE` — such as `61`, `52` or `62`.
- `LANE_CNT` — such as `2`, `1` or `3`. `2` is most rows.
- `PARK_LANE` — such as `N` or `B`. `N` is most rows.
- `DIVSR_TYPE` — such as `0`, `2` or `3`. `0` is most rows.
- `DIVSR_WIDT` — from `0` to `999`.
- `COND_DATE` — such as `20251101` or `20251212`.
- `CUR_AADT` — from `0` to `245181`.
- `ACCESS_CTR` — such as `3`, `1` or `2`. `3` is most rows.
- `TOLL_CODE` — such as `0` or `2`. `0` is most rows.
- `STREET_NAM` — such as `MAIN ST`, `AMERICAN LEGION MEM HW` or `WILLIAM PENN HW`.
- `TRAF_RT_NO` — such as `PA` or `US`.
- `TRAF_RT__1` — such as `000`, `080` or `006`. `000` is most rows.
- `TRAF_RT__2` — such as `B` or `A`.
- `BGN_DESC` — such as `SEGMENT` or `BRIDGE`.
- `END_DESC` — such as `SEGMENT` or `BRIDGE`.
- `MAINT_RESP` — such as `30`, `40` or `20`.
- `URBAN_RURA` — such as `1`, `4` or `2`. `1` is most rows.
- `NHS_IND` — such as `N`, `Y` or `S`. `N` is most rows.
- `TANDEM_TRL` — such as `4`, `1` or `2`. `4` is most rows.
- `ACCESS_TAN` — such as `N`, `6` or `7`. `N` is most rows.
- `INTERST_NE` — one of `N` or `Y`. `N` is most rows.
- `NHPN_IND` — one of `N` or `Y`. `N` is most rows.
- `NORM_ADMIN` — such as `00100000`, `00200000` or `00300000`.
- `NORM_TRAFF` — such as `00100000`, `00200000` or `00300000`.
- `NORM_SHLD_` — such as `00100000` or `00200000`.
- `NLF_ID` — from `-1` to `725929`.
- `SIDE_IND` — one of `1` or `2`. `1` is most rows.
- `NLF_CNTL_B` — from `0` to `260611`.
- `NLF_CNTL_E` — from `0` to `263265`.
- `CUM_OFFSET` — from `0` to `1884960`.
- `CUM_OFFS_1` — from `4` to `1889216`.
- `X_VALUE_BG` — such as `-80.51901` or `-75.2119`.
- `Y_VALUE_BG` — such as `40.25572` or `39.93728`.
- `X_VALUE_EN` — such as `-75.55256` or `-75.15549`.
- `Y_VALUE_EN` — such as `39.94924` or `40.15982`.
- `GRAPHIC_LE` — from `0` to `10095`.
- `KEY_UPDATE` — such as `20190421`, `20180914` or `20190428`.
- `ATTR_UPDAT` — such as `20260315`, `20260222` or `20260809`.
- `OVERALL_PV` — from `0` to `100`.
- `SEG_STATUS` — one of `A` or `C`. `A` is most rows.
- `PAVMT_CYCL` — one of `0`, `2` or `1`.
- `DRAIN_CYCL` — such as `1`, `4` or `3`.
- `GDRAIL_CYC` — such as `2`, `1` or `4`.
- `DISTRICT_S` — such as `A` or `B`.
- `TRT_TYPE_N` — such as `L` or `H`.
- `PA_BYWAY_I` — such as `N`, `1` or `2`. `N` is most rows.
- `STREET_N_1` — such as `I 80` or `NORTH STAR WY`.
- `TRAF_RT__3` — such as `US` or `PA`.
- `TRAF_RT__4` — such as `000`, `220` or `015`. `000` is most rows.
- `TRAF_RT__5` — such as `T` or `B`.
- `TRAF_RT__6` — such as `US` or `PA`.
- `TRAF_RT__7` — such as `000`, `030` or `322`. `000` is most rows.
- `TRAF_RT__8` — such as `T`.
- `TRXN_FLAG` — one of `U` or `I`. `U` is most rows.
- `ROUTE_DIR` — such as `N`, `E` or `S`. `N` is most rows.
- `BUS_PLAN_N` — such as `4`, `3` or `2`.
- `EXP_WAY_NE` — such as `N` or `Y`. `N` is most rows.
- `HPMS_SAMP_` — such as `0`, `1` or `2`. `0` is most rows.
- `MILE_POINT` — such as `000.5` or `001.0`.
- `IS_STRUCTU` — such as `0`, `1` or `2`. `0` is most rows.
- `GOVT_LVL_C` — such as `1`, `4` or `3`. `1` is most rows.
- `HOV_TYPE` — one of `0` or `1`. `0` is most rows.
- `HOV_LANES` — one of `0`, `2` or `1`. `0` is most rows.
- `PAR_SEG_IN` — such as `0` or `1`. `0` is most rows.
- `HPMS_DIVSR` — such as `0`, `3` or `2`. `0` is most rows.
- `IRI_CUR_FL` — one of `0` or `1`. `0` is most rows.
- `DRAIN_SWT` — such as `0` or `3`. `0` is most rows.
- `GDRAIL_SWT` — such as `0`, `2` or `3`.
- `PAVMT_SWT` — such as `0` or `1`. `0` is most rows.
- `SHLD_COND_` — such as `0` or `2`. `0` is most rows.
- `FED_AID_PR` — such as `N` or `Y`. `N` is most rows.
- `DRAIN_CNT` — from `0` to `91`.
- `GDRAIL_CNT` — from `0` to `38`.
- `PVMNT_TRTM` — such as `B1` or `B3`. `B1` is most rows.
- `PVMNT_IND` — such as `B` or `C`. `B` is most rows.
- `IRI_YEAR` — such as `2025` or `2018`.
- `OPI_YEAR` — such as `2025` or `2024`.
- `IRI_RATING` — such as `GOOD`, `EXCELLENT` or `POOR`.
- `OPI_RATING` — such as `GOOD`, `FAIR` or `POOR`.
- `SURFACE_YE` — such as `2023` or `2025`.
- `SEGMENT_MI` — from `0.0008` to `1.89`.
- `LANE_MILES` — from `0.0015` to `8.75`.
- `CYCLE_MAIN` — such as `02`, `04` or `01`.
- `BIKE_LANE` — such as `N` or `Y`.
- `ST_RT_NO` — such as `0080`, `0022` or `0006`.
- `PVMNT_COND`, `MAPID`, `STREET_N_2`, `LEN` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `Shape_Length`, `Shape_Leng` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
`CTY_CODE`, `ST_RT_NO` and `SEG_NO` together are unique on every row. They identify one state road segment in PennDOT's Roadway Management System, which the OpenDataPhilly page names as the source.
The geometry is linestring or multilinestring.
Some rows have no geometry.

## Example queries

Rows per `DIVSR_TYPE`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "DIVSR_TYPE", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_state_roads/pa_state_roads.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_state_roads/pa_state_roads.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_state_roads.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-state-roads/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
