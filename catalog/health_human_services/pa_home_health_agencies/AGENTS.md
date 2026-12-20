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

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `ID` — unique on every row, such as `3105`.
- `LONGITUDE` — from `-80.45` to `-74.79`.
- `LATITUDE` — from `39.8` to `42.21`.
- `NAME` — such as `BAYADA HOME HEALTH CARE, INC.`, `AVEANNA HEALTHCARE` or `CARE OPTIONS FOR KIDS`.
- `STREET` — such as `27 BROOKWOOD AVENUE`, `829 SCRANTON CARBONDALE HIGHWAY` or `1 BELMONT AVENUE SUITE 800`.
- `CITY` — such as `PHILADELPHIA`, `HARRISBURG` or `PITTSBURGH`.
- `ZIP_CODE` — from `15001` to `19611`.
- `COUNTY` — such as `PHILADELPHIA`, `DELAWARE` or `MONTGOMERY`.
- `TELEPHONE` — such as `(717)617-2706`, `(888)923-5842` or `(570)383-7502`.
- `GEOCODING_` — `1` on every row.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The rows cover the whole of Pennsylvania. Filter on `COUNTY` or on the geometry to keep Philadelphia.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_home_health_agencies/pa_home_health_agencies.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_home_health_agencies.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-home-health-agencies/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
