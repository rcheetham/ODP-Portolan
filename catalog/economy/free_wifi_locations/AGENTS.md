# AGENTS.md — Free Wi-Fi Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

These dataset, dashboard and app tools identify what city-owned sites have free public Wi-Fi available. Between 2025 and 2026, all of these sites are slated to receive fiber install and Meraki Wi-Fi routers that greatly increase the speed and quality of available Wi-Fi.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/free_wifi_locations/free_wifi_locations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`free_wifi_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/free-wifi/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
