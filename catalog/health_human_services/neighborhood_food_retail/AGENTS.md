# AGENTS.md — Neighborhood Food Retail

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset is derived from the Neighborhood Food Retail in Philadelphia report. The report, and accompanying online resource gallery, looks at neighborhood availability of "high-produce supply stores” (e.g., supermarkets, produce stores, farmers’ markets) in relation to “low-produce supply stores” (like dollar stores, pharmacies, and convenience stores).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/neighborhood_food_retail/neighborhood_food_retail.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one 2010 census block group.

- `geoid10` — the block group GEOID. Every value matches `geoid10` in `census_block_groups_2010`.
- `non_residential` — `Yes` for a block group with no residents. Its measures are null.
- `total_hpss`, `hpss_per1000`, `pct_hpss`, `hpss_access` — high-produce supply stores. The report defines them as supermarkets, produce stores and farmers' markets.
- `total_lpss`, `lpss_per1000` — low-produce supply stores, such as dollar stores, pharmacies and convenience stores.
- `hpss_access` — `Moderate or High Access`, `Low Access` or `No Access`.
- `supermarket_access`, `high_poverty` — `Yes` or `No`.
- `pct_vehicle_availability`, `pct_poverty`, `total_restaurants` — context measures.

## Data quality & usage notes

The `hpss` and `lpss` names are abbreviations of the report terms: high-produce supply stores and low-produce supply stores. The City metadata catalog defines each column. `collection.json` carries those definitions in `table:columns`.

## Example queries

Block groups by access and poverty:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT hpss_access, high_poverty, count(*) AS block_groups
FROM read_parquet(getvariable('base') || '/health_human_services/neighborhood_food_retail/neighborhood_food_retail.parquet')
WHERE non_residential = 'No'
GROUP BY 1, 2 ORDER BY 1, 2;
```

## Versions

`neighborhood_food_retail.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/neighborhood-food-retail/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
