# AGENTS.md — Vision Zero Crash Data (2013 to 2017)

Guidance for AI agents and LLMs working with this collection.

## Overview

Crashes in Philadelphia from 2013 to 2017 that were not on an interstate road, from the Pennsylvania Department of Transportation (PennDOT). The City uses the data for policy planning and analysis to support the Vision Zero program.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2013_2017_vision_zero/crashes_2013_2017_vision_zero.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one reportable crash. `crn` is unique. The data comes from PennDOT. Its current
[data dictionary](https://gis.penndot.pa.gov/gishub/crashZip/Crash_Data_Dictionary_2026.pdf)
defines most of the columns, and `table:columns` in `collection.json` repeats those definitions.

- `crn` — the crash record number.
- Columns that end in `_count` — a number of people or vehicles.
- `maj_inj_count`, `mod_inj_count`, `min_inj_count`, `ped_maj_inj_count`, `fatal_or_maj_inj` —
  major, moderate and minor injuries. These are older names. The current dictionary does not define them.
- Flags, such as `pedestrian` or `speeding` — `1` if the crash meets the criteria and `0` if not.
- `weather`, `illumination`, `road_condition` and the other codes are from the time of the
  release. PennDOT changed some codes later, so do not read them with the current dictionary without a check.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- Crashes on interstates are not in the data. [crashes_annual](../crashes_annual/AGENTS.md)
  has them, and has current codes for the same years. `crn` joins the two.
- The release does not change. It is a snapshot for Vision Zero analysis.

## Example queries

Crashes and people killed in each year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT crash_year, count(*) AS crashes, sum(fatal_count) AS killed, sum(ped_death_count) AS pedestrians_killed
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2013_2017_vision_zero/crashes_2013_2017_vision_zero.parquet')
GROUP BY crash_year ORDER BY crash_year;
```

The same crashes in the annual files, with their current severity code:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT a.MAX_SEVERITY_LEVEL AS current_code, v.max_severity_level AS release_code, count(*) AS n
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2013_2017_vision_zero/crashes_2013_2017_vision_zero.parquet') v
JOIN read_parquet('https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_annual/year=2017/crashes_annual.parquet') a ON a.CRN = v.crn
GROUP BY ALL ORDER BY n DESC;
```

## Versions

`crashes_2013_2017_vision_zero.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vision-zero-crash-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
