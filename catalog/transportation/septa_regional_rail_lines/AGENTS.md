# AGENTS.md — SEPTA Regional Rail Lines

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA Regional Rail lines.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_regional_rail_lines/septa_regional_rail_lines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Route_Name` — the line, such as `Paoli/Thorndale` or `Airport`.
- `Miles` — the length SEPTA recorded.

## Data quality & usage notes

The lines run outside Philadelphia, into Delaware and New Jersey.

## Example queries

SEPTA's length beside the computed length:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Route_Name, round(Miles, 1) AS septa_miles, round(sum(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 5280, 1) AS computed_miles
FROM read_parquet(getvariable('base') || '/transportation/septa_regional_rail_lines/septa_regional_rail_lines.parquet')
GROUP BY ALL ORDER BY septa_miles DESC;
```

## Versions

`septa_regional_rail_lines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
