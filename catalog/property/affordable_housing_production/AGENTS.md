# AGENTS.md — Affordable Housing Production

Guidance for AI agents and LLMs working with this collection.

## Overview

The Division of Housing and Community Development (DHCD) provides funding to developers to build and maintain affordable housing units throughout the city. This dataset includes all DHCD-funded housing projects completed since 1994 for which there is data.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/affordable_housing_production/affordable_housing_production.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one affordable housing project that the City funded.

- `project_name`, `developer_name` — the project and its developer. Some project names repeat, such as `Homeownership Rehabilitation Program`.
- `address` — the site. `SCATTERED SITE` marks projects on many lots, and those rows have no geometry.
- `project_type` — `Rental`, `Special Needs`, `Homeownership`, or a combination with `;`.
- `total_units` — the units in the project.
- `accessible_units`, `sensory_units`, `visitable_units` — units built to each accessibility standard. Null on most rows.
- `development_type` — such as `New Construction` or `Preservation (occupied)`. Null on most rows, and some rows hold the text `NULL`.
- `fiscal_year_complete` — the fiscal year of completion. Null for projects under construction.
- `status` — `Complete` or `Under Construction`.

## Data quality & usage notes

Treat the text `NULL` in `development_type` as null. Split `project_type` on `;` to count each type.

## Example queries

Units completed per fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fiscal_year_complete, count(*) AS projects, sum(total_units) AS units
FROM read_parquet(getvariable('base') || '/property/affordable_housing_production/affordable_housing_production.parquet')
WHERE status = 'Complete'
GROUP BY 1 ORDER BY 1 DESC LIMIT 10;
```

## Versions

`affordable_housing_production.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/affordable-housing-production/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
