# AGENTS.md — Tobacco Retailer Permits

Guidance for AI agents and LLMs working with this collection.

## Overview

Retailers apply for a tobacco permit through an online application system, entering name, address, and other relevant business information. These data are cleaned and stored in a database maintained by the Department of Public Health.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/tobacco_retailer_permits/tobacco_retailer_permits.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one retailer permit in one year.

- `unique_retailer_id` — the retailer. It repeats across years. A few repeat within one year.
- `permit_year` — the permit year. The table has no rows for 2023.
- `business_name`, `street_address`, `location_detail`, `zip_code` — the retailer. Some `street_address` values hold only the city, state and ZIP Code.
- `latitude`, `longitude` — the coordinates. Two rows hold `0`.
- `planning_district` — the planning district name. It matches `planningdistrict` in `tobacco_retailer_density_caps`.

## Example queries

Permits by year and planning district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT permit_year, planning_district, count(DISTINCT unique_retailer_id) AS retailers
FROM read_parquet(getvariable('base') || '/health_human_services/tobacco_retailer_permits/tobacco_retailer_permits.parquet')
GROUP BY 1, 2 ORDER BY 1 DESC, 3 DESC LIMIT 10;
```

## Versions

`tobacco_retailer_permits.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/tobacco-retailer-permits/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
