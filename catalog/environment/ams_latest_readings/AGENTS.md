# AGENTS.md — AMS Latest Air Quality Sensor Readings

Guidance for AI agents and LLMs working with this collection.

## Overview

The latest air quality sensor readings managed by the Air Management Systems (AMS) division of the Philadelphia Department of Public Health (PDPH).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ams_latest_readings/ams_latest_readings.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one station with its latest hourly reading.

- `site_name` — the station code. Some values end with a space. Most match `site_name` in `air_monitoring_stations`.
- `site_id` — the nine-digit EPA site number, such as `421010078`.
- `site_address` — the station address.
- `carbon_monoxide_ppm`, `nitrogen_dioxide_ppm`, `ozone_ppb`, `pm10_ug_m3`, `pm25_ug_m3`, `sulfur_dioxide_ppb` — the readings. Null where the station does not measure that pollutant.
- `sample_timestamp`, `sample_hour` — the hour of the reading. All rows share one hour.
- `site_type` — an empty string on every row.

## Data quality & usage notes

- The table holds only the latest hour. Each refresh replaces it, so the archive in `versions/` is the only history, at the refresh interval.
- The `nitrogen_dioxide_ppm` values are tens, which is the usual scale for parts per billion. Check the unit with the source before you use it.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trim(site_name) AS site, pm25_ug_m3, ozone_ppb, sample_timestamp
FROM read_parquet(getvariable('base') || '/environment/ams_latest_readings/ams_latest_readings.parquet')
ORDER BY pm25_ug_m3 DESC NULLS LAST;
```

## Versions

`ams_latest_readings.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ams-latest-air-quality-sensor-readings/)). The catalog
checks the source daily and records a new version at most every 1 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
