# AGENTS.md — PPR Swimming Pools

Guidance for AI agents and LLMs working with this collection.

## Overview

The location of swimming pools in Philadelphia run by Parks and Recreation.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_swimming_pools/ppr_swimming_pools.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `pool_name` — the pool. It is unique.
- `site_name`, `park_name`, `label`, `official_name`, `alias` — names.
- `pool_type` — `OUTDOOR` or `INDOOR`.
- `pool_status` — `ACTIVE` or `INACTIVE`.
- `pool_maxdepth_ft`, `pool_mindepth_ft` — depth in feet. Null on about half of rows.
- `ada_lift`, `ada_access`, `ada_restrooms`, `gender_neutral_restrooms` — `Y` or `N`.
- `ppr_park_id`, `ppr_site_id`, `ppr_building_id`, `ppr_amenity_id`, `ppr_asset_id` — PPR identifiers. Every `ppr_park_id` matches `ppr_properties`.
- districts — `ppr_prog_district`, `ppr_ops_district`, `council_district`, `police_district`, `ppr_ranger_district`.
- `pool_open_date` — null on every row.

## Example queries

Active pools with an ADA lift:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT pool_name, park_name, council_district
FROM read_parquet(getvariable('base') || '/environment/ppr_swimming_pools/ppr_swimming_pools.parquet')
WHERE pool_status = 'ACTIVE' AND ada_lift = 'Y'
ORDER BY 1;
```

## Versions

`ppr_swimming_pools.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-swimming-pools/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
