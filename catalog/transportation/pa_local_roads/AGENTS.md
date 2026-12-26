# AGENTS.md — PA Local Roads

Guidance for AI agents and LLMs working with this collection.

## Overview

Public roads, including those not maintained by the PA Dept. of Transportation.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_local_roads/pa_local_roads.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer covers all of Pennsylvania. PennDOT publishes no current field
definitions. Its [2008 attribute sheet](https://www.pasda.psu.edu/download/padot/DataDictionary/PENNDOT_Local_roads_attribute_data.pdf)
defines a few columns:

- `CTY_CODE` — "PennDOT County Code", `01` to `67`. Philadelphia is `67`.
- `ID` — "Record ID number".
- `ELEMENTLEV` — the "Microstation Design File Level". The sheet gives `13` for
  "Township road" and `15` for "Other public road". Most rows in Philadelphia
  are `15`. The data also holds levels that the sheet does not list.
- `ELEMENTSTY` — the "Microstation Design File Line code".

The shapefile cuts each column name to 10 characters. PennDOT's own
[local roads service](https://gis.penndot.pa.gov/gis/rest/services/opendata/pennsylvanialocalroads/MapServer/0)
gives the full names:

| Column | PennDOT name |
|---|---|
| `DISTRICT_N` | `DISTRICT_NO` |
| `SEGMENT_NU` | `SEGMENT_NUMBER` |
| `SEG_LNGTH_` | `SEG_LNGTH_FEET` |
| `CUM_SEG_LN` | `CUM_SEG_LNGTH_FEET` |
| `BEGIN_ROUT` | `BEGIN_ROUTE_NUMBER` |
| `BEGIN_LATI` | `BEGIN_LATITUDE` |
| `BEGIN_LONG` | `BEGIN_LONGITUDE` |
| `BEGIN_SEGM` | `BEGIN_SEGMENT` |
| `BEGIN_STAT` | `BEGIN_STATE_ROUTE_NUMBER` |
| `BEGIN_OFFS` | `BEGIN_OFFSET` |
| `END_TERMIN` | `END_TERMINUS` |
| `END_TERM_T` | `END_TERM_TYPE` |
| `END_ROUTE_` | `END_ROUTE_NUMBER` |
| `END_LATITU` | `END_LATITUDE` |
| `END_LONGIT` | `END_LONGITUDE` |
| `END_SEGMEN` | `END_SEGMENT` |
| `END_STATE_` | `END_STATE_ROUTE_NUMBER` |
| `SEGMENT_LE` | `SEGMENT_LENGTH_MILES` |
| `UNIMPROVED` | `UNIMPROVED_MILES` |
| `GRAVEL_MIL` | `GRAVEL_MILES` |
| `SEAL_COATE` | `SEAL_COATED_MILES` |
| `BITUMINOUS` | `BITUMINOUS_MILES` |
| `BRICK_MILE` | `BRICK_MILES` |
| `CONCRETE_M` | `CONCRETE_MILES` |
| `EST_AVERAG` | `EST_AVERAGE_DAILY_TRAFFIC` |
| `RIGHT_OF_W` | `RIGHT_OF_WAY_WIDTH` |
| `CART_WAY_W` | `CART_WAY_WIDTH` |
| `DIRECTION_` | `DIRECTION_CODE` |
| `BRIDGE_COU` | `BRIDGE_COUNT` |
| `RAIL_ROAD_` | `RAIL_ROAD_CROSSING_PER_SEGMENT` |
| `FUNCTIONAL` | `FUNCTIONAL_CLASS` |
| `TRUCK_DAIL` | `TRUCK_DAILY_TRAFFIC_PERCENT` |
| `TURNBACK_I` | `TURNBACK_INDICATOR` |
| `FIPS_AREA_` | `FIPS_AREA_CODE` |
| `TYPE_OF_AR` | `TYPE_OF_AREA` |
| `TRAFFIC_PA` | `TRAFFIC_PATTERN` |
| `STRUCTURAL` | `STRUCTURAL_CONDITION` |
| `POSTED_BON` | `POSTED_BONDING` |
| `NO_OF_LANE` | `NO_OF_LANES` |
| `SHOULDER_T` | `SHOULDER_TYPE` |
| `SHOULDER_W` | `SHOULDER_WIDTH` |
| `SPEED_LIMI` | `SPEED_LIMIT` |
| `PARKING_LA` | `PARKING_LANE_WIDTH` |
| `MEDIAN_TYP` | `MEDIAN_TYPE` |
| `GEOMEDIA_S` | `GEOMEDIA_SORT` |
| `SURFACE_TY` | `SURFACE_TYPE_CD` |
| `GIS_UPDATE` | `GIS_UPDATE_DT` |

Other notes, measured:

- `LRS_ID` and `GPID` are unique on every row.
- `MUNICIPAL1` is the municipality name, such as `PHILADELPHIA`.
- `BEGIN_LATI`, `BEGIN_LONG`, `END_LATITU` and `END_LONGIT` are text, and most
  rows hold `.0`. Use `geometry`.
- `OFFSET_BGN`, `TRAFFIC_PA`, `NSFA_IND` and `LEN` each hold one value on every
  row. `LIQUID_FUE` and `BIFURCATED` are null on every row.

## Data quality & usage notes

- The geometry is linestring or multilinestring. Some rows have no geometry.
- In Philadelphia, the sum of `SEG_LNGTH_` (`SEG_LNGTH_FEET`) is close to the
  length of `geometry`, but not equal.
- PennDOT describes the layer as "Public roads, including those not
  maintained by the PA Dept. of Transportation".

## Example queries

Miles of local road in Philadelphia, by the `ELEMENTLEV` road level:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ELEMENTLEV", count(*) AS segments, round(sum("SEG_LNGTH_") / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/pa_local_roads/pa_local_roads.parquet')
WHERE "CTY_CODE" = '67'
GROUP BY 1 ORDER BY 3 DESC;
```

The local road segments in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "LR_NAME", "LR_TYPE", "SEG_LNGTH_"
FROM read_parquet(getvariable('base') || '/transportation/pa_local_roads/pa_local_roads.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_local_roads.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-local-roads/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
