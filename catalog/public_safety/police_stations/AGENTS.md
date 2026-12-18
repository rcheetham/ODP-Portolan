# AGENTS.md — Police Stations

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of Police Stations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/police_stations/police_stations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `dist_num` — the police district as a decimal number. It is unique.
- `location` — the address or intersection. One address holds two stations.
- `phone__` — the phone number without the area code, such as `686-3220`.

## Data quality & usage notes

Every `dist_num` matches `dist_numc` in `police_districts` after you pad it to two characters.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.dist_numc, s.location
FROM read_parquet(getvariable('base') || '/public_safety/police_stations/police_stations.parquet') s
JOIN read_parquet(getvariable('base') || '/boundaries/police_districts/police_districts.parquet') d
  ON d.dist_numc = lpad(s.dist_num::int::varchar, 2, '0')
ORDER BY 1;
```

## Versions

`police_stations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/police-stations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
