# AGENTS.md — SEPTA Transit Stops

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA bus, trolley and rail stops. SEPTA describes the layer as "Transit stops for Fall 2026 signup".

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_transit_stops/septa_transit_stops.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Line` — the route code. Every value matches `LineAbbr` in `septa_transit_routes`.
- `Direction` — `Northbound`, `Southbound`, `Eastbound`, `Westbound`, `Inbound`, `Outbound` or `Loop`.
- `Sequence` — the position of the stop along the route in that direction, from `1`.
- `Stop_ID`, `Stop_Abbr` — the stop. One row is one stop on one route in one direction, so a `Stop_ID` repeats once for each route and direction that serves it.
- `Stop_Name` — the stop name. Some `Stop_ID` values carry more than one name.
- `Longitude`, `Latitude` — the stop position, as numbers. They repeat the geometry.
- The SEPTA item title names the Fall 2026 signup. The service name still reads `Transit_Stops_(Spring_2025)`.

## Data quality & usage notes

One row is a stop on a route, not a physical stop. Count distinct `Stop_ID` values to count stops.

The layer covers the five-county SEPTA area, not only Philadelphia.

## Example queries

Routes that serve each stop:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Stop_ID, any_value(Stop_Name) AS stop_name, list(DISTINCT Line ORDER BY Line) AS routes
FROM read_parquet(getvariable('base') || '/transportation/septa_transit_stops/septa_transit_stops.parquet')
GROUP BY Stop_ID
ORDER BY len(routes) DESC
LIMIT 10;
```

Stops of one route in order:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Direction, Sequence, Stop_Name
FROM read_parquet(getvariable('base') || '/transportation/septa_transit_stops/septa_transit_stops.parquet')
WHERE Line = '23'
ORDER BY Direction, Sequence;
```

## Versions

`septa_transit_stops.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
