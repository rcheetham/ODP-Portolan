# AGENTS.md — SEPTA Trolley Stations

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA trolley stations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_trolley_stations/septa_trolley_stations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `StopName` — the station name. `Providence Road` and `Springfield Road` each appear twice.
- `LineAbbr` — the route code, or a comma-separated list for a shared station, such as `D1, D2`.
- `Lon`, `Lat` — the station position, as numbers.

## Data quality & usage notes

Split `LineAbbr` on `', '` to get one row per route.

## Example queries

Stations per route:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trim(r) AS route, count(*) AS stations
FROM read_parquet(getvariable('base') || '/transportation/septa_trolley_stations/septa_trolley_stations.parquet'), unnest(string_split(LineAbbr, ',')) AS u(r)
GROUP BY 1 ORDER BY 1;
```

## Versions

`septa_trolley_stations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
