# AGENTS.md — SEPTA Regional Rail Stations

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA Regional Rail stations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_regional_rail_stations/septa_regional_rail_stations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Station_Na` — the station name. `North Philadelphia` appears twice, once for each line that serves it.
- `Line_Name` — the line, such as `Paoli Thorndale Line`. The names differ from `Route_Name` in `septa_regional_rail_lines`, which reads `Paoli/Thorndale`.
- `Latitude`, `Longitude` — the station position, as numbers.
- `GlobalID` — a unique id per row.

## Data quality & usage notes

Most station names match `Station` in `septa_regional_rail_station_summary`. Seven summary names do not.

Stations outside Pennsylvania are included, such as those on the Wilmington/Newark and Trenton lines.

## Example queries

Stations per line:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Line_Name, count(*) AS stations
FROM read_parquet(getvariable('base') || '/transportation/septa_regional_rail_stations/septa_regional_rail_stations.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

Stations inside the Philadelphia city limits:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT s.Station_Na, s.Line_Name
FROM read_parquet(getvariable('base') || '/transportation/septa_regional_rail_stations/septa_regional_rail_stations.parquet') s
JOIN read_parquet(getvariable('base') || '/boundaries/city_limits/city_limits.parquet') c
  ON ST_Intersects(s.geometry, c.geometry)
ORDER BY 1;
```

## Versions

`septa_regional_rail_stations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
