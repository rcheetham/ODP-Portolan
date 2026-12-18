# AGENTS.md — Police Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Police district boundaries. A police Captain is responsible for each district.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/police_districts/police_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `dist_numc` — the police district as two-character text, such as `01` or `77`. It is unique.

## Data quality & usage notes

Every `dist_numc` in `police_service_areas` matches a row here. Keep it as text to keep the leading zero.

## Example queries

Service areas per district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.dist_numc, count(*) AS psas
FROM read_parquet(getvariable('base') || '/boundaries/police_districts/police_districts.parquet') d
JOIN read_parquet(getvariable('base') || '/boundaries/police_service_areas/police_service_areas.parquet') p USING (dist_numc)
GROUP BY 1 ORDER BY 1;
```

## Versions

`police_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/police-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
