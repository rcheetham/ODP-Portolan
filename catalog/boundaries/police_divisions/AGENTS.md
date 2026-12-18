# AGENTS.md — Police Divisions

Guidance for AI agents and LLMs working with this collection.

## Overview

Police division boundaries. Divisions are aggregations of police districts.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/police_divisions/police_divisions.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `div_name` — the division code, such as `CPD`, `NEPD` or `SWPD`. It is unique.

## Data quality & usage notes

`div_code` in `police_service_areas` uses the same codes, and every one matches a row here.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.div_name, count(*) AS psas
FROM read_parquet(getvariable('base') || '/boundaries/police_divisions/police_divisions.parquet') d
JOIN read_parquet(getvariable('base') || '/boundaries/police_service_areas/police_service_areas.parquet') p
  ON p.div_code = d.div_name
GROUP BY 1 ORDER BY 1;
```

## Versions

`police_divisions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/police-divisions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
