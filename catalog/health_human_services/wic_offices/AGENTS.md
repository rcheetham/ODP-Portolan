# AGENTS.md — Women, Infants & Children (WIC) Offices

Guidance for AI agents and LLMs working with this collection.

## Overview

The Special Supplemental Nutrition Program for Women, Infants, and Children (WIC) .

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/wic_offices/wic_offices.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name`, `address`, `address_2`, `zip`, `phone_number` — the office. `zip` is stored as a decimal number.
- `arc_street`, `arc_zip` — the geocoder input. The source aliases are `Street or Intersection` and `ZIP Code`.
- `match_addr`, `score`, `match_type`, `status`, `loc_name`, `side`, `addr_type`, `user_fld` — geocoder output.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT name, address, phone_number
FROM read_parquet(getvariable('base') || '/health_human_services/wic_offices/wic_offices.parquet')
ORDER BY 1;
```

## Versions

`wic_offices.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/women-infants-children-wic-offices/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
