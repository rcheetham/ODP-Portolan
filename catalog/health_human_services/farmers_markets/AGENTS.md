# AGENTS.md — Farmers' Market Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset includes information about farmers' markets in Philadelphia, including contact information, operating hours, and payment options. This information is pulled and compiled from Farmers' Market Managers and Operators and updated throughout the season.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/farmers_markets/farmers_markets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name`, `operator`, `address`, `zip` — the market. Some `zip` values start with a space.
- `hours_<day>_start`, `hours_<day>_end`, `hours_<day>_exceptions` — hours as `HH:MM` text, for `mon` to `sun`. The Monday columns are null on every row.
- `season_year_round` — `Yes` or `No`. `season_opening_month`, `season_opening_day`, `season_closing_month`, `season_closing_day` — the season of the other markets.
- `payment_cash`, `payment_credit`, `payment_snap`, `payment_fmnp`, `payment_philly_food_bucks`, `payment_low_cost` — `Yes` or `No`. `payment_other_low_cost` is free text.
- `transit_bus`, `transit_trolley`, `transit_subway`, `transit_regional_rail` — route lists as text. `transit_parking` holds codes such as `FOST` that the source does not define.
- `contact_*` — website, phone, email and social media. `contact_twitter` is null on every row.
- `date_opening`, `date_closing` — null on every row.
- `editdate` — the last edit of the row.

## Example queries

Markets that take SNAP on Saturday:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT name, address, hours_sat_start, hours_sat_end
FROM read_parquet(getvariable('base') || '/health_human_services/farmers_markets/farmers_markets.parquet')
WHERE payment_snap = 'Yes' AND hours_sat_start IS NOT NULL
ORDER BY 1;
```

## Versions

`farmers_markets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/farmers-markets-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
