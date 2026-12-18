# AGENTS.md — Philadelphia Hospitals

Guidance for AI agents and LLMs working with this collection.

## Overview

A list of hospitals and their location in Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/hospitals/hospitals.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `hospital_name`, `street_address`, `zip_code`, `phone_number` — the hospital. Some values start or end with a space.
- `hospital_type` — such as `General medical`, `Behavioral health` or `Rehabilitation`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT hospital_type, count(*) AS hospitals
FROM read_parquet(getvariable('base') || '/health_human_services/hospitals/hospitals.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`hospitals.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-hospitals/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
