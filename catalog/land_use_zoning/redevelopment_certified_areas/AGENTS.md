# AGENTS.md — Redevelopment Certified Areas

Guidance for AI agents and LLMs working with this collection.

## Overview

Development certified areas, i.e. areas deemed blighted and eligible for urban renewal by the Philadelphia City Planning Commission under the amended Pennsylvania Urban Redevelopment Law.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/redevelopment_certified_areas/redevelopment_certified_areas.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name` — the redevelopment area, such as `CENTER CITY`. It is unique.
- `year` — a year as text, from 1948 to 2011.
- `type` — `Redevelopment Area Plan`, or the same plus a blight certification.
- `correspredevplan` — the redevelopment plan and its amendment years, such as `Whitman (1964)`.
- `planningdistrict` — the planning district or districts, as text.
- `status` — `Active` or null.
- `expireyear`, `mostrecentrecert` — the expiration year and the latest recertification year.
- `perimeter` — the perimeter from the source. Null on some rows.
- `area_manual`, `field`, `field_1` — null on every row.

## Example queries

Areas by certification decade:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT left(year, 3) || '0s' AS decade, count(*) AS areas
FROM read_parquet(getvariable('base') || '/land_use_zoning/redevelopment_certified_areas/redevelopment_certified_areas.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`redevelopment_certified_areas.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/redevelopment-certified-areas/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
