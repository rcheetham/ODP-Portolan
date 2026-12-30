# AGENTS.md — Philadelphia Traffic Crashes - Annual

Guidance for AI agents and LLMs working with this collection.

## Overview

The reportable traffic crashes in Philadelphia, one file per year since 2006, from the Pennsylvania Department of Transportation (PennDOT). OpenDataPhilly joined PennDOT's table of crashes to its table of flags. Each row is one crash, with its time, place, conditions, vehicles, people and injuries. Crashes on interstate highways are included.

## Accessing the data

There is one GeoParquet file per calendar year, at `year=<YYYY>/crashes_annual.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_annual/year=2025/crashes_annual.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/crashes_annual/year=*/crashes_annual.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a
column in the file. A filter on `year` reads only the files that it needs.
The vector tiles show the newest year only.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one reportable crash. `CRN` is unique. PennDOT's
[data dictionary](https://gis.penndot.pa.gov/gishub/crashZip/Crash_Data_Dictionary_2026.pdf)
defines the columns and lists every code. `table:columns` in `collection.json` repeats
the definitions. The columns up to `WZ_WORKERS_INJ_KILLED` come from PennDOT's table of
crashes. The columns after it come from the table of flags.

- `CRN` — the crash record number.
- Columns that end in `_COUNT` — a number of people or vehicles, such as `FATAL_COUNT` or `PED_DEATH_COUNT`.
- Flags, such as `PEDESTRIAN`, `HIT_RUN` or `SPEEDING_RELATED` — `1` if the crash meets the
  criteria and `0` if not.
- `FLAG_INTERSECTION_RELATED` — the flag of that name. The table of crashes has a column
  with the same name, `INTERSECTION_RELATED`, with `Y` and `N`.
- `CRASH_YEAR`, `CRASH_MONTH`, `DAY_OF_WEEK`, `HOUR_OF_DAY`, `TIME_OF_DAY` — when the crash
  happened. The data has no day of the month. `TIME_OF_DAY` is hours and minutes without
  a separator, so `930` is 9:30. `99` in `HOUR_OF_DAY` and `9999` in `TIME_OF_DAY` mean unknown.
- `DEC_LATITUDE`, `DEC_LONGITUDE` — the place in decimal degrees, as PennDOT gives it.
- `INTERSTATE`, `STATE_ROAD`, `LOCAL_ROAD` — flags for the kind of road.

PennDOT's codes for the columns used most:

| Column | Codes |
|---|---|
| `MAX_SEVERITY_LEVEL` | `0` property damage only, `1` fatal, `2` suspected serious injury, `3` suspected minor injury, `4` possible injury, `8` injury of unknown severity, `9` unknown if injured |
| `COLLISION_TYPE` | `0` non-collision, `1` rear-end, `2` head-on, `3` backing, `4` angle, `5` sideswipe (same direction), `6` sideswipe (opposite direction), `7` hit fixed object, `8` hit non-motorist, `9` other or unknown (expired), `98` other, `99` unknown |
| `DAY_OF_WEEK` | `1` Sunday to `7` Saturday |
| `ILLUMINATION` | `1` daylight, `2` dark without streetlights, `3` dark with streetlights, `4` dusk, `5` dawn, `6` dark with unknown lighting, `8` other, `9` unknown |
| `WEATHER1`, `WEATHER2` | `1` blowing sand, soil or dirt, `2` blowing snow, `3` clear, `4` cloudy, `5` fog, smog or smoke, `6` freezing rain or drizzle, `7` rain, `8` severe crosswinds, `9` sleet or hail, `10` snow, `98` other, `99` unknown |
| `ROAD_CONDITION` | `1` dry, `2` ice or frost, `3` mud, dirt or gravel, `4` oil, `5` sand, `6` slush, `7` snow, `8` water, `9` wet, `22` mud, sand, dirt or oil (expired), `98` other, `99` unknown |
| `TCD_TYPE` | `0` not applicable, `1` flashing traffic signal, `2` traffic signal, `3` stop sign, `4` yield sign, `5` active railroad crossing controls, `6` passive railroad crossing controls, `7` police officer or flagman, `8` other, `9` unknown |
| `RELATION_TO_ROAD` | `1` on roadway, `2` shoulder, `3` median, `4` roadside, `5` outside trafficway, `6` in parking lane, `7` gore of a ramp, `9` unknown |

## Data quality & usage notes

- A crash without a usable place has a null `geometry`. The tiles do not show it. The first
  year, 2006, has many of these. Count crashes from the rows, not from the map.
- Some columns are nearly empty in the early years. `SECONDARY_CRASH`, `INTERSECTION_RELATED`
  and `WEATHER2` start to be common around 2019 and 2020. `EST_HRS_CLOSED` nearly
  stops in 2020.
  A change in these columns is a change in the reports, not in the crashes.
- `COUNTY`, `DISTRICT`, `MUNICIPALITY`, `ATV_ROUTE`, `LIMIT_70MPH` and `SNOWMOBILE` have only
  one value, so they carry no information.
- The City's five-year collections, such as
  [crashes_2021_2025](../crashes_2021_2025/AGENTS.md), leave out crashes on interstates
  and
  some others, many of them on ramps and expressways. They also have some crashes across the county
  line. `CRN` joins the two. Use this collection for trends, because its years do not overlap.
- Suspected serious injuries rise sharply in 2019 and stay higher. The dictionary does not say
  why. Find the reason before you call it a trend.
- Crashes that PennDOT does not count as reportable are not in the data.

## Example queries

Crashes and people killed in each year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS crashes, sum(FATAL_COUNT) AS killed,
       sum(PED_DEATH_COUNT) AS pedestrians_killed, sum(BICYCLE_DEATH_COUNT) AS bicyclists_killed
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/crashes_annual/year=*/crashes_annual.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

Crashes in one year that involved a pedestrian, in a box of about one kilometer around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT CRN, CRASH_MONTH, HOUR_OF_DAY, MAX_SEVERITY_LEVEL, ST_AsText(geometry) AS point
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_annual/year=2025/crashes_annual.parquet')
WHERE PEDESTRIAN = 1
  AND ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571))
ORDER BY CRASH_MONTH, HOUR_OF_DAY;
```

## Versions

Each calendar year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `crashes_annual-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is yearly ([source](https://opendataphilly.org/datasets/philadelphia-crashes-annual/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
