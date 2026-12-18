# AGENTS.md — ARCHIVED: Healthy Chinese Takeout

Guidance for AI agents and LLMs working with this collection.

## Overview

This is archived and no longer an ongoing PDPH program. Data available as a point in time snapshot in 2015.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/healthy_chinese_takeout/healthy_chinese_takeout.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `NAME`, `ADDRESS`, `ZIP` — the restaurant. `ZIP` is stored as a decimal number.

## Data quality & usage notes

- The program ended. The table is a snapshot from 2015.
- `NAME` mixes upper and lower case, and some names start with spaces. `CHINA HOUSE` and `China House` are separate values. Compare with `upper(trim(NAME))`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT upper(trim(NAME)) AS name, count(*) AS restaurants
FROM read_parquet(getvariable('base') || '/health_human_services/healthy_chinese_takeout/healthy_chinese_takeout.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`healthy_chinese_takeout.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/healthy-chinese-takeout/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
