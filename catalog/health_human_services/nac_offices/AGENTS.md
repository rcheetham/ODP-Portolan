# AGENTS.md — Neighborhood Advisory Committee (NAC) Offices

Guidance for AI agents and LLMs working with this collection.

## Overview

DHCD’s Neighborhood Advisory Committee (NAC) Program offers community-based non-profit organizations the opportunity to lead and engage neighborhood residents in activities that support the City’s core objectives.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/nac_offices/nac_offices.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one Neighborhood Advisory Committee office.

- `organization`, `street_address`, `zip_code` — the office. One organization has two offices.
- `nac_coordinator`, `phone_number`, `email_address`, `website_url` — the contact.

## Data quality & usage notes

`neighborhood_resources` lists the same offices with more columns.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT organization, nac_coordinator, phone_number
FROM read_parquet(getvariable('base') || '/health_human_services/nac_offices/nac_offices.parquet')
ORDER BY 1;
```

## Versions

`nac_offices.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/neighborhood-advisory-committees-nacs/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
