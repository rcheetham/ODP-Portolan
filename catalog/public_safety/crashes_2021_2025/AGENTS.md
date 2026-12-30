# AGENTS.md — Philadelphia Traffic Crashes (2021 to 2025)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set contains crash data for the years 2021 to 2025 from the Pennsylvania Department of Transportation (PennDOT). This is a subset of the annual Crash Data compiled and released by PennDOT for the entire state. This collection mirrors the `collision_crash_2021_2025` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2021_2025/crashes_2021_2025.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one reportable crash. `crn` is unique. PennDOT's
[data dictionary](https://gis.penndot.pa.gov/gishub/crashZip/Crash_Data_Dictionary_2026.pdf)
defines the columns, and `table:columns` in `collection.json` repeats the definitions. The
[annual guide](../crashes_annual/AGENTS.md) lists the codes used most.

- `crn` — the crash record number. The source stores it as a decimal number. Cast it to
  `BIGINT` before you join it.
- Columns that end in `_count` — a number of people or vehicles.
- Flags, such as `pedestrian` or `hit_run` — `1` if the crash meets the criteria and `0` if not.
- `intersection_related_x`, `intersection_related_y` — the same name comes from PennDOT's
  table of crashes and from its table of flags.
- `lat_dd`, `lon_dd` — columns that the City adds. The dictionary does not define them.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- Crashes on interstates are not in the data. [crashes_annual](../crashes_annual/AGENTS.md) has them.
- Some rows are from other counties. Filter on `county = 67` to keep Philadelphia.
- The windows of the City's five-year collections overlap. Do not stack two of them.

## Example queries

Crashes and people killed in each year in Philadelphia:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT crash_year::INT AS crash_year, count(*) AS crashes, sum(fatal_count)::INT AS killed
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2021_2025/crashes_2021_2025.parquet')
WHERE county = 67
GROUP BY ALL ORDER BY crash_year;
```

Crashes that involved a bicycle in a box of about one kilometer around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS n
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2021_2025/crashes_2021_2025.parquet')
WHERE bicycle = 1
  AND ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`crashes_2021_2025.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/crashes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
