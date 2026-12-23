# AGENTS.md — PA Transportation Improvement Projects (Points)

Guidance for AI agents and LLMs working with this collection.

## Overview

PennDOT Transportation Improvement Projects as derived from the Multi-Modal Project Management System (MPMS).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_tip_points/pa_tip_points.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `GPID` — unique on every row, such as `980350354`.
- `PROJECT_ID` — from `112` to `124797`.
- `PROJECT_TI` — such as `Long Line Paint Contract`, `District-Wide Small Site` or `SURFACE IMPROVEMENT`.
- `PROJECT_ST` — such as `CAND`, `ACT` or `COMP`.
- `PROJECT_CL` — such as `GMNT`, `HRST` or `SAFE`.
- `PROJECT__1` — such as `General Maintenance`, `Highway Restoration` or `Safety Improvement`.
- `PROJECT_IM` — such as `Resurfacing`, `Bridge Replacement` or `RESURFACE                  :`.
- `PROJECT_SH` — 
- `IMPROVEMEN` — such as `Resurface`, `Bridge Replacement` or `Restoration`.
- `IMPROVEM_1` — such as `00023`, `00007` or `00022`.
- `IMPROVEM_2` — such as `Resurface`, `Bridge Replacement` or `Restoration`.
- `TYP_FRST_A` — 
- `MAJOR_PROJ` — one of `N` or `Y`. `N` is most rows.
- `PLANNING_P` — such as `SPC`, `DVRPC` or `Interstate`.
- `RESPONSIBL` — such as `05`, `06` or `08`.
- `PRIMARY_ST` — such as `0080`, `0000` or `0081`.
- `DISTRICT_S` — such as `0` or `000`.
- `PRIMARY_LO` — from `0` to `9999`.
- `PROJECT_TO` — from `0` to `1147.2`.
- `LOCAL_PROJ` — one of `N` or `Y`. `N` is most rows.
- `LET_RESPON` — such as `CO` or `DIST`.
- `GEOGRAPHIC` — such as `Districtwide` or `Various locations in District 5-0.`.
- `PROJECT__2` — such as `CAND`, `ACT` or `COMP`.
- `PROJECT__3` — such as `Candidate`, `Active` or `Completed`.
- `POTENTIAL_` — such as `C` or `P`.
- `POTENTIAL1` — such as `2012` or `2011`.
- `POTENTIA_1` — from 2011 to 2030. Null on most rows.
- `EST_CONSTR` — from `0` to `4000000000`.
- `TYP_FLAG` — one of `N` or `Y`. `N` is most rows.
- `TIP_FLAG` — one of `N` or `Y`. `N` is most rows.
- `STIP_FLAG` — one of `N` or `Y`. `N` is most rows.
- `DECADE_OF_` — one of `N` or `Y`. `N` is most rows.
- `TYP_PROPOS` — one of `N` or `Y`. `N` is most rows.
- `OBLIGATION` — one of `N` or `Y`. `N` is most rows.
- `LET_FLAG` — such as `A` or `E`. `A` is most rows.
- `LET_DATE` — such as `20120621` or `20501225`.
- `LET_DATE_D` — such as `06-21-12` or `12-25-50`.
- `OPEN_FLAG` — such as `A` or `E`.
- `OPEN_DATE` — such as `20111015` or `20121015`.
- `NTP_FLAG` — such as `A` or `E`. `A` is most rows.
- `NTP_DATE` — such as `20120719` or `20340302`.
- `COMPLETION` — such as `A` or `E`. `A` is most rows.
- `COMPLETI_1` — such as `20121026` or `20071030`.
- `FISCALLY_R` — such as `E`.
- `FISCAL_DAT` — such as `20040520` or `20060525`.
- `PHYSICALLY` — such as `E` or `A`.
- `PHYSICAL_D` — such as `20060525` or `20120419`.
- `PROJECT_MA` — such as `Courtney Lyle` or `CONSTRUCTION`.
- `PROJECT__4` — such as `6102056680` or `8146787046`.
- `PROJECT__5` — such as `clyle@pa.gov` or `hwindisch@pa.gov`.
- `UNDER_CONS` — one of `N` or `Y`. `N` is most rows.
- `COMPLETED` — one of `Y` or `N`. `Y` is most rows.
- `FUTURE_DEV` — one of `N` or `Y`. `N` is most rows.
- `IN_DEVELOP` — one of `N` or `Y`. `N` is most rows.
- `PROJECT__6` — such as `COMPLETED`, `N/A` or `UNDER CONSTRUCTION`. `COMPLETED` is most rows.
- `PROJECT_CR` — from 1999 to 2026.
- `CAPITAL_BU` — from `0` to `2022`.
- `CAPTIAL_BU` — one of `N` or `Y`. `N` is most rows.
- `CAPITAL__1` — one of `N` or `Y`. `N` is most rows.
- `PLANNING_1` — such as `Southwestern Pennsylvania Commission MPO` or `Interstate`.
- `RESPONSI_1` — such as `District 5-0`, `District 6-0` or `District 8-0`.
- `RESPONSI_2` — such as `02`, `06` or `64`.
- `RESPONSI_3` — such as `Allegheny`, `Berks` or `Westmoreland`.
- `PROJECT_SP` — such as `PennDOT` or `PENNDOT`. `PennDOT` is most rows.
- `SD_BRIDGE_` — one of `N` or `Y`. `N` is most rows.
- `OPEN_TO_TR` — from 1976 to 2026. Null on most rows.
- `ORIGINAL_C` — from `0` to `537978374`.
- `CURRENT_CO` — from `0` to `366042368`.
- `ESTIMATED_` — from 1037 to 3031. Null on some rows.
- `DOI_DATE` — from 2013 to 2022. Null on most rows.
- `DOI_ID` — from `0` to `100902`.
- `PRIMARY_PR` — from `112` to `124797`.
- `PRIMARY_CO` — from `0` to `570064424`.
- `PRIMARY__1` — one of `Y` or `N`. `Y` is most rows.
- `HAS_CONSTR` — one of `T` or `F`. `T` is most rows.
- `HAS_FINAL_` — one of `F` or `T`. `F` is most rows.
- `HAS_PRELIM` — one of `F` or `T`. `F` is most rows.
- `HAS_PLAN_R` — one of `F` or `T`. `F` is most rows.
- `HAS_RIGHT_` — one of `F` or `T`. `F` is most rows.
- `HAS_STUDY_` — one of `F` or `T`. `F` is most rows.
- `HAS_UTILIT` — one of `F` or `T`. `F` is most rows.
- `CTY_CODE` — such as `02`, `06` or `64`.
- `ST_RT_NO` — such as `0080`, `0081` or `0015`.
- `JURIS` — one of `1` or `9`. `1` is most rows.
- `DISTRICT_N` — such as `05`, `06` or `08`.
- `SEG_BGN` — such as `0010`, `0020` or `0030`.
- `OFFSET_BGN` — from `0` to `9918`.
- `SEG_END` — such as `0010`, `0020` or `0030`.
- `OFFSET_END` — from `0` to `9954`.
- `SEG_PT_BGN` — such as `00100000`, `00200000` or `00300000`.
- `SEG_PT_END` — such as `00000000`, `00100000` or `00400000`.
- `SEG_LNGTH_` — from `0` to `263265`.
- `NLF_ID` — from `-1` to `725929`.
- `SIDE_IND` — one of `1`, `2` or `9`. `1` is most rows.
- `NLF_CNTL_B` — from `0` to `262648`.
- `NLF_CNTL_E` — from `0` to `263265`.
- `CUM_OFFSET` — from `0` to `320292`.
- `CUM_OFFS_1` — from `0` to `320557`.
- `COUNTY_MUN` — such as `67301`, `02301` or `41301`.
- `MUNICIPALI` — such as `301`, `204` or `205`.
- `MUNICIPA_1` — such as `PHILADELPHIA`, `PITTSBURGH` or `WILLIAMSPORT`.
- `HOUSE_DIST` — such as `68`, `111` or `84`.
- `SENATE_DIS` — such as `23`, `25` or `50`.
- `CONGRESS_D` — such as `15`, `9` or `14`.
- `HOUSE_LEGI` — such as `Clint Owlett (R)`, `Jonathan A. Fritz (R)` or `Joe Hamm (R)`.
- `SENATE_LEG` — such as `Gene Yaw (R)`, `Cris Dush (R)` or `Michele Brooks (R)`.
- `CONGRESS_L` — such as `Glenn Thompson (R)`, `Dan Meuser (R)` or `Guy Reschenthaler (R)`.
- `COUNTY_NAM` — such as `ALLEGHENY`, `BERKS` or `WESTMORELAND`.
- `BRIDGE_WOR` — one of `N` or `Y`. `N` is most rows.
- `RECORD_UPD` — such as `20210529`, `20190512` or `20260801`. `20210529` is most rows.
- `CREATED_DA` — from 2019 to 2026.
- `LAST_EDITE` — from 2019 to 2026.
- `GEOM_LENGT` — from `0` to `352507`.
- `BRIDGE_W_1` — one of `N` or `Y`. `N` is most rows.
- `GIS_UPDATE` — from 2017 to 2026.
- `GIS_GEOMET` — in 2026 on every row.
- `PUBLIC_NAR` — 
- `FID_` — unique on every row, such as `980350354`.
- `BRKEYS` — such as `36069`.
- `TRANSPORT_`, `CODE_ID`, `TIP_PROPOS`, `STREET_NAM`, `GEOMETRY_T` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
The geometry is point.

## Example queries

Rows per `PROJECT_ST`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "PROJECT_ST", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_tip_points/pa_tip_points.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_tip_points/pa_tip_points.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_tip_points.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-transportation-improvement-projects/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
