# AGENTS.md — SEPTA High-Speed Stations

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA high-speed (subway and elevated) stations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_highspeed_stations/septa_highspeed_stations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Route` — `B`, `L` or `M`, the code of the high-speed line.
- `Station` — the station name. Five names appear on two lines, such as `Girard` on `B` and on `L`.
- `Latitude`, `Longitude` — the station position, as numbers.

## Data quality & usage notes

The two rows of a shared name sit at different positions. They are separate stations on separate lines. Use `Route` and `Station` together as the key.

## Example queries

Stations per line:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Route, count(*) AS stations
FROM read_parquet(getvariable('base') || '/transportation/septa_highspeed_stations/septa_highspeed_stations.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`septa_highspeed_stations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
