# AGENTS.md — Air Monitoring Stations

Guidance for AI agents and LLMs working with this collection.

## Overview

Street location and types of pollutants sampled at each PDPH air monitoring station.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/air_monitoring_stations/air_monitoring_stations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one Health Department air monitoring station.

- `site_name` — a station code, such as `SWA` or `ROX`. It is unique.
- `address` — the station address.
- The other columns are `Y` or `N`, one for each pollutant or method that the station measures, such as `pm2_5`, `ozone`, `no2`, `tsp_metals` and `met`.

## Data quality & usage notes

`toxics_to15` has one lowercase `y`. Compare the flags in upper case. `ams_latest_readings` uses the same station codes for most stations.

## Example queries

Stations that measure fine particulates:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT site_name, address
FROM read_parquet(getvariable('base') || '/environment/air_monitoring_stations/air_monitoring_stations.parquet')
WHERE upper(pm2_5) = 'Y'
ORDER BY 1;
```

## Versions

`air_monitoring_stations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/air-monitoring-stations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
