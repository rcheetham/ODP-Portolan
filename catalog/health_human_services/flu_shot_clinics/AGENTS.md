# AGENTS.md — Flu Shot Clinic Schedule and Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Flu shot clinic schedule and locations for the City of Philadelphia. Locations include Philadelphia Department of Public Health District Health Centers, federally qualified health centers and community flu clinics.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/flu_shot_clinics/flu_shot_clinics.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `facility_name`, `address`, `zip` — the clinic. `zip` is stored as a decimal number, and some values are outside Philadelphia.
- `facility` — such as `Community Flu Clinic`. A single space on some rows.
- `days`, `hours` — free text, such as `Monday - Friday`.
- `eligibility` — who may get a shot.
- `phone` — `N/A` on most rows.

## Data quality & usage notes

The `days` values name dates without a year. The table is one season's list.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT facility, count(*) AS clinics
FROM read_parquet(getvariable('base') || '/health_human_services/flu_shot_clinics/flu_shot_clinics.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`flu_shot_clinics.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is annually ([source](https://opendataphilly.org/datasets/flu-shot-clinic-schedule-and-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
