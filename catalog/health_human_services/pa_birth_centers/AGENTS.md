# AGENTS.md — PA Birth Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Birth Centers includes the locations of birth facilities in Pennsylvania. A birth center is a medical facility, specializing in childbirth, that is less restrictive and more homelike than a hospital.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_birth_centers/pa_birth_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `ID` — unique on every row, such as `16633301`.
- `LONGITUDE` — such as `-79.9749`, `-76.2467` or `-76.0782`.
- `LATITUDE` — such as `39.9376`, `40.3134` or `40.411`.
- `WEBSITE` — unique on every row, such as `https://lebanonvalleymidwifery.com`.
- `NAME` — unique on every row, such as `BIRTH CARE & FAMILY HEALTH SERVICES`.
- `STREET` — unique on every row, such as `1138 GEORGETOWN ROAD`.
- `CITY` — unique on every row, such as `CHRISTIANA`.
- `ZIP_CODE` — unique on every row, such as `15222`.
- `COUNTY` — one of `BERKS`, `ALLEGHENY` or `LANCASTER`.
- `TELEPHONE` — unique on every row, such as `(412)321-6884`.
- `CERTAINTY`, `STATE` — each holds one value on every row, so they carry no information.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The rows cover the whole of Pennsylvania. Filter on `COUNTY` or on the geometry to keep Philadelphia.

## Example queries

Rows per `ID`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ID", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_birth_centers/pa_birth_centers.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_birth_centers/pa_birth_centers.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_birth_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-birth-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
