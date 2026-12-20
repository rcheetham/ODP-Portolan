# AGENTS.md — OPS Anti Violence and Overdose Prevention Grants (service areas)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset represents anti-violence and overdose prevention grants administered by the Office of Public Safety. Data includes the program location and ZIP codes served. This collection mirrors the `ops_grants_service_areas` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ops_grant_service_areas/ops_grant_service_areas.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one grant of the Office of Public Safety to a community organization.

- `id` — unique on every row, such as `1`.
- `program_name` — such as `Alternatives to Gun Violence` or `Cook, Eat, Connect, and Get Paid`.
- `org_name` — such as `AMANDLA, Inc. (Safe-Hub Philadelphia)`, `Black Muslim Men United` or `FamFrequency Productions Inc`.
- `grant_type` — such as `Community Expansion Grant (CEG) Cohort 3`.
- `grant_grouping` — such as `Violence Prevention` or `Community and Family Healing`. `Violence Prevention` is most rows.
- `status` — one of `Active` or `Inactive`. `Active` is most rows.
- `start_award_date` — from 2025 to 2026.
- `end_award_date` — from 2025 to 2026.
- `grant_amount` — from `4800` to `900000`.
- `program_areas_served` — one value on every row.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is multipolygon or polygon.

## Example queries

Rows per `grant_grouping`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "grant_grouping", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/ops_grant_service_areas/ops_grant_service_areas.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "id", "program_name", "org_name", "grant_type", "grant_grouping", "status", "start_award_date", "end_award_date"
FROM read_parquet(getvariable('base') || '/public_safety/ops_grant_service_areas/ops_grant_service_areas.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`ops_grant_service_areas.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ops-anti-violence-and-overdose-prevention-grants/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
