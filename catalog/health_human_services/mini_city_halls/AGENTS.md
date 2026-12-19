# AGENTS.md — Mini City Halls Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Facilitated by the Mayor's Office of Community Engagement, Mini City Halls are community spaces throughout the City - located in each of the 10 Council Districts, where constituents can receive assistance on a range of city services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/mini_city_halls/mini_city_halls.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one Mini City Hall. The description says there is one in each of the 10 Council districts.

- `facility_name`, `address` — the location.
- `ac_no` — a number from 1 to 10. Each `contact_email` holds the same number, such as `NCACDistrict4@phila.gov`. The City metadata catalog defines it as the "AC (Action Center) Number, corresponding to local Council District".
- `community_mgr`, `contact_email`, `contact_phone` — the contact.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ac_no, facility_name, address
FROM read_parquet(getvariable('base') || '/health_human_services/mini_city_halls/mini_city_halls.parquet')
ORDER BY ac_no;
```

## Versions

`mini_city_halls.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/mini-city-halls/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
