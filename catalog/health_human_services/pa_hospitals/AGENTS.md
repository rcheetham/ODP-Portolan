# AGENTS.md — PA Hospitals

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Hospitals layer contains the latitude and longitude coordinates of hospitals in Pennsylvania. A hospital is an institution in which sick or injured persons are given medical or surgical treatment.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_hospitals/pa_hospitals.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `LONGITUDE` — from `-80.4962` to `-74.867`.
- `LATITUDE` — from `39.7516` to `42.134`.
- `STREET` — such as `1 Hospital Drive`, `100 North Academy Avenue` or `1 Guthrie Square`.
- `ZIP_CODE` — from `15009` to `19611`.
- `COUNTY` — such as `Allegheny`, `Philadelphia` or `Montgomery`.
- `ID_NUMBER` — unique on every row, such as `101101`.
- `WEBSITE` — such as `https://www.upmc.com`, `http://www.upmc.com` or `https://www.slhn.org`.
- `NAME` — unique on every row, such as `ADVANCED SURGICAL HOSPITAL`.
- `CITY` — such as `Philadelphia`, `Pittsburgh` or `York`.
- `TELEPHONE` — unique on every row, such as `(570) 208-3310`.
- `EXEC_NAME` — such as `Timothy Harclerode` or `Brian Fritz`.
- `EXEC_TITLE` — such as `Chief Medical Officer`.
- `CERTAINTY` — `00` on every row.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The rows cover the whole of Pennsylvania. Filter on `COUNTY` or on the geometry to keep Philadelphia.

## Example queries

Rows per `EXEC_TITLE`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "EXEC_TITLE", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_hospitals/pa_hospitals.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_hospitals/pa_hospitals.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_hospitals.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-hospitals/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
