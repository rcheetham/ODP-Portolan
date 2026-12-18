# AGENTS.md — Traffic Calming Devices

Guidance for AI agents and LLMs working with this collection.

## Overview

Point-based dataset showing the approximate locations where Traffic Calming Devices exist in the street to reduce speeding of motor vehicles. Traffic Calming Devices examples are speed cushions, speed humps, and speed tables.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/traffic_calming_devices/traffic_calming_devices.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one traffic calming device, such as a speed cushion.

- `id` — the project, such as `SC-871`. Case varies, and a project can have many devices.
- `seg_id` — the street segment. Null on some rows. Almost all others match `seg_id` in `street_centerline`.
- `install_dt` — the install date.

## Data quality & usage notes

Compare `id` in upper case.

## Example queries

Devices installed per year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(install_dt) AS year, count(*) AS devices
FROM read_parquet(getvariable('base') || '/transportation/traffic_calming_devices/traffic_calming_devices.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`traffic_calming_devices.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/traffic-calming/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
