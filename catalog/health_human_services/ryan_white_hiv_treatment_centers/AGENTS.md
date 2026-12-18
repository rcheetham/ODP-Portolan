# AGENTS.md — Ryan White HIV Treatment Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

Street location, contact information and hours of PDPH-funded HIV Treatment Centers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/ryan_white_hiv_treatment_centers/ryan_white_hiv_treatment_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `site_name` — the organization. Many sites share one organization.
- `sub_name` — the site.
- `address`, `location_detail`, `zip_code` — the location. `zip_code` is stored as a decimal number.
- `phone` — the phone. Some values include an extension.
- `addtl_info` — the age group for a few youth sites, such as `Patients 12 to 24 years of age`.
- `phone_extension` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT site_name, sub_name, address, addtl_info
FROM read_parquet(getvariable('base') || '/health_human_services/ryan_white_hiv_treatment_centers/ryan_white_hiv_treatment_centers.parquet')
WHERE addtl_info IS NOT NULL;
```

## Versions

`ryan_white_hiv_treatment_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ryan-white-hiv-treatment-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
