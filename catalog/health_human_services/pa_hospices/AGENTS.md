# AGENTS.md — PA Hospices

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of Pennsylvania hospices, according to the PA Department of Health's quality assurance database. A hospice is a home providing care for the sick or terminally ill.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_hospices/pa_hospices.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `ID` — unique on every row, such as `07391600`.
- `LONGITUDE` — from `-80.4627` to `-74.8005`.
- `LATITUDE` — from `39.8104` to `42.2161`.
- `WEBSITE` — such as `https://www.gentivahs.com` or `https://www.amedisys.com`.
- `NAME` — such as `ASERACARE HOSPICE`, `GRANE HOSPICE CARE, INC.` or `BAYADA HOSPICE`.
- `STREET` — unique on every row, such as `1 MAIN AVENUE`.
- `CITY` — such as `PITTSBURGH`, `HARRISBURG` or `BETHLEHEM`.
- `ZIP_CODE` — such as `15146`, `17111` or `19034`.
- `COUNTY` — such as `ALLEGHENY`, `MONTGOMERY` or `BUCKS`.
- `TELEPHONE` — unique on every row, such as `(201)218-1447`.
- `CERTAINTY`, `STATE` — each holds one value on every row, so they carry no information.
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
FROM read_parquet(getvariable('base') || '/health_human_services/pa_hospices/pa_hospices.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_hospices.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-hospices/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
