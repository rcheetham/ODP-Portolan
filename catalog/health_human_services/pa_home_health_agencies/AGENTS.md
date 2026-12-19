# AGENTS.md — PA Home Health Agencies

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of home health care agencies in Pennsylvania, according to the PA Department of Health's Quality Assurance Database. Home Health care agencies specialize in providing skilled nursing services, home health aides, and other therapeutic services, such as physical therapy, in patients' homes.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_home_health_agencies/pa_home_health_agencies.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pa_home_health_agencies.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-home-health-agencies/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
