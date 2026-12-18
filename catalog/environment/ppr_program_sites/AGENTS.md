# AGENTS.md — Parks & Recreation Program Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

Point location features for all PPR Program site locations. This dataset includes recreation centers, playgrounds, older adult centers, swimming pools, and environmental education centers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_program_sites/ppr_program_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `park_name` — the site.
- `program_type` — such as `PPR_REC`, `OLDER_ADULT_CENTER` or `ENVIRONMENTAL_EDUCATION_CENTER`.
- `site_class` — `A`, `B` or `S`.
- `building`, `gym` — `Y` or `N`.
- `comments` — such as `Closed for Rebuild`.
- `dpp_asset_id`, `label_number`, `data_source` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT program_type, site_class, count(*) AS sites
FROM read_parquet(getvariable('base') || '/environment/ppr_program_sites/ppr_program_sites.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`ppr_program_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-program-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
