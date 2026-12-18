# AGENTS.md — Correctional Facilities Locations (points)

Guidance for AI agents and LLMs working with this collection.

## Overview

These layers illustrate 10 correctional facilities in the City, administered by the Philadelphia Prisons System. This collection mirrors the `Correctional_Pts` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/correctional_facilities_points/correctional_facilities_points.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name`, `shortname` — the facility and its short name, such as `PICC`. Each is unique.
- `oncampus` — `On` or `Off`. Some values hold extra spaces or line breaks.
- `housing` — `Yes` on every row. Some values end with a line break.
- `address`, `telephone` — contact details.

## Data quality & usage notes

Trim `oncampus` and `housing` before you compare them.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trim(oncampus, E' \r\n') AS campus, count(*) AS facilities
FROM read_parquet(getvariable('base') || '/public_safety/correctional_facilities_points/correctional_facilities_points.parquet')
GROUP BY 1;
```

## Versions

`correctional_facilities_points.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/correctional-facilities-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
