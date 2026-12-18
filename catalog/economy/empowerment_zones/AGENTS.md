# AGENTS.md — Empowerment Zones

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes commercial and industrial zones, i.e. areas with specific federal-granted special amenities (tax incentives, loans/grants) meant to attract and support businesses in blighted areas.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/empowerment_zones/empowerment_zones.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ZONE_NAME` — the zone: American Street, North Central or West Philadelphia.
- `EMPZN_ID` — the zone number, 1 to 3.
- `PERIMETER` — the perimeter from the source. Two zones carry the same value, so do not rely on it.

## Data quality & usage notes

The column names are in capitals. Quote them in SQL if your client folds case. The `e_zones` column of `commercial_corridors` uses abbreviations such as `ASEZ`, `NCEZ` and `WPEZ` for the same zones.

## Example queries

Commercial corridors in each zone:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT z.ZONE_NAME, count(*) AS corridors
FROM read_parquet(getvariable('base') || '/economy/empowerment_zones/empowerment_zones.parquet') z
JOIN read_parquet(getvariable('base') || '/economy/commercial_corridors/commercial_corridors.parquet') c
  ON ST_Intersects(z.geometry, c.geometry)
GROUP BY 1;
```

## Versions

`empowerment_zones.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/empowerment-zones/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
