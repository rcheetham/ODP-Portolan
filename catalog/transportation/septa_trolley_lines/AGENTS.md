# AGENTS.md — SEPTA Trolley Lines

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA trolley lines.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_trolley_lines/septa_trolley_lines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Route` — the route code, such as `D1` or `T5`.
- `Route_Name` — the termini, such as `Media to 69th St TC`.
- `District_1` — `Elmwood`, `Callowhill` or `Victory`.
- `Revenue` — `City` or `Suburban`.

## Data quality & usage notes

`septa_trolley_stations` has stations for every route except `G1`. Its `LineAbbr` can list several routes.

## Example queries

Length of each line in miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Route, Route_Name, round(sum(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/septa_trolley_lines/septa_trolley_lines.parquet')
GROUP BY ALL ORDER BY 1;
```

## Versions

`septa_trolley_lines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
