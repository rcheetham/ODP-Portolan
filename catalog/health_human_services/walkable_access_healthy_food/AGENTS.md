# AGENTS.md — ARCHIVED: Philadelphia Food Access (walkable access)

Guidance for AI agents and LLMs working with this collection.

## Overview

The City archived this dataset and does not update it. The Neighborhood Food Retail dataset replaces it. This collection mirrors the `Walkable_Access_Healthy_Food` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/walkable_access_healthy_food/walkable_access_healthy_food.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one 2010 census block.

- `GEOID` — the block GEOID. Every value matches `geoid10` in `census_blocks_2010`.
- `ACCESS_` — the access level, such as `High Access`, `Low Access` or `No Access`.

## Data quality & usage notes

The City archived this dataset. `neighborhood_food_retail` replaces it.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ACCESS_, count(*) AS blocks
FROM read_parquet(getvariable('base') || '/health_human_services/walkable_access_healthy_food/walkable_access_healthy_food.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`walkable_access_healthy_food.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is none, because the City archived it ([source](https://opendataphilly.org/datasets/archived-philadelphia-food-access/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
