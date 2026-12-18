# AGENTS.md — Neighborhood Resources

Guidance for AI agents and LLMs working with this collection.

## Overview

Dataset with the contact information for Housing Counseling Agencies, Neighborhood Advisory Committees, and Neighborhood Energy Centers. .

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/neighborhood_resources/neighborhood_resources.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one agency. The table joins Housing Counseling Agencies, Neighborhood Advisory Committees and Neighborhood Energy Centers.

- `agency`, `street_address`, `zip_code`, `phone_number`, `website_url` — the agency.
- `hca`, `nac`, `nec` — `Yes` when the agency is of that kind, and null when it is not. An agency can be more than one kind.
- `foreclosure`, `pre_purchase`, `specialty` — housing counseling details, as in `housing_counseling_agencies`.
- `nac_coordinator`, `email_address` — NAC contacts.
- `languages`, `accessibility`, `parking`, `programs` — text. Lists use ` | ` between items.

## Example queries

Agencies by kind:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT coalesce(hca, '-') AS hca, coalesce(nac, '-') AS nac, coalesce(nec, '-') AS nec, count(*) AS agencies
FROM read_parquet(getvariable('base') || '/health_human_services/neighborhood_resources/neighborhood_resources.parquet')
GROUP BY 1, 2, 3 ORDER BY 4 DESC;
```

## Versions

`neighborhood_resources.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/neighborhood-resources/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
