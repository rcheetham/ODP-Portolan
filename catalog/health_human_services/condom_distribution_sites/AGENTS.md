# AGENTS.md — Condom Distribution Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

Street location and hours of stores and organizations that distribute PDPH Freedom Condom-branded condoms.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/condom_distribution_sites/condom_distribution_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `site_name` — the site. A few names repeat, such as `Early Head Start`.
- `address`, `zip` — the location. `zip` is stored as a decimal number. `city` and `state` are the same on every row.
- `hours` — free text, such as `9A-5P` or `Varies`. Null on a few rows.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT CAST(zip AS INTEGER) AS zip, count(*) AS sites
FROM read_parquet(getvariable('base') || '/health_human_services/condom_distribution_sites/condom_distribution_sites.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`condom_distribution_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/condom-distribution-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
