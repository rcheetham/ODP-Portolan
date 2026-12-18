# AGENTS.md — Zoning Steep Slope Protected Area

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of the City's Steep Slope Overlay district enacted in the Zoning Code of December 2011 and made effective August 22, 2012. See code for further details.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/zoning_steep_slope/zoning_steep_slope.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer is one multipolygon.

- `overlay_na` — `Steep Slope Protection Area`.
- `regulation` — `Earth moving activity on steep slopes`.
- `code_secti` — the zoning code section.
- `code_sec_1` — a link to the old code library site.
- `overlay_sy` — `[N/A]`.
- `sunset_dat` — a single space.

## Example queries

Parcels that touch the overlay:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS parcels
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_steep_slope/zoning_steep_slope.parquet') z
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
  ON ST_Intersects(z.geometry, o.geometry);
```

## Versions

`zoning_steep_slope.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/zoning-steep-slope-protected-area/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
