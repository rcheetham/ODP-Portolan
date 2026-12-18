# AGENTS.md — PPR Help Locators

Guidance for AI agents and LLMs working with this collection.

## Overview

Point representations of help locators that provide location information to use when calling for emergency services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppr_help_locators/ppr_help_locators.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one emergency locator sign on a park trail.

- `locator_id` — the sign code. A few repeat.
- `trail_system` — such as `WISSAHICKON`, `PENNYPACK` or `SRT_SCHUYLKILL_BANKS`.
- `address_911` — the address to give to 911 for the sign.
- `access_address_911` — the nearest access point for responders.
- `locator_status` — `EXISTING` on every row.
- `comments` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trail_system, count(*) AS locators
FROM read_parquet(getvariable('base') || '/public_safety/ppr_help_locators/ppr_help_locators.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`ppr_help_locators.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-help-locators/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
