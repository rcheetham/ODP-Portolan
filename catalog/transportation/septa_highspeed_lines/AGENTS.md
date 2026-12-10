# AGENTS.md — SEPTA High-Speed Lines

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA high-speed (subway and elevated) lines.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_highspeed_lines/septa_highspeed_lines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Route` — `B`, `L` or `M`, the same codes as `septa_highspeed_stations`.
- `Miles` — the length SEPTA recorded.

## Data quality & usage notes

The transit routes layer also has a route `B`, with no geometry. Use this layer for the line shape.

## Example queries

Stations on each line, with its length:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT l.Route, round(l.Miles, 1) AS miles, count(s.Station) AS stations
FROM read_parquet(getvariable('base') || '/transportation/septa_highspeed_lines/septa_highspeed_lines.parquet') l
JOIN read_parquet(getvariable('base') || '/transportation/septa_highspeed_stations/septa_highspeed_stations.parquet') s USING (Route)
GROUP BY ALL ORDER BY 1;
```

## Versions

`septa_highspeed_lines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
