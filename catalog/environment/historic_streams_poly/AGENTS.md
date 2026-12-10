# AGENTS.md — Historic Streams (areas)

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia streams as mapped by Charles Ellet in 1842, and a previous study of historic streams by the Philadelphia Water Department. This collection holds the stream areas.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/historic_streams_poly/historic_streams_poly.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name` — `"Delaware River, Schuylkill River"`.
- `source` — `"1843 Ellet section 1 2 3 4 6"`, as the publisher wrote it.

## Data quality & usage notes

One polygon: the 1840s river areas. The stream lines are in `historic_streams_arc`.

## Example queries

The river area in square miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT round(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/environment/historic_streams_poly/historic_streams_poly.parquet');
```

## Versions

`historic_streams_poly.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/historic-streams/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
