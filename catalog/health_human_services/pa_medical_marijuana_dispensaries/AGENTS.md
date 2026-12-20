# AGENTS.md — PA Medical Marijuana Dispensaries

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Medical Marijuana Dispensaries dataset includes facilities where medical marijuana is dispensed. When possible, efforts were made to confirm the rooftop location of each medical marijuana dispensary.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_medical_marijuana_dispensaries/pa_medical_marijuana_dispensaries.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `FACILITY_N` — such as `Curaleaf`, `Verilife` or `Beyond Hello`.
- `LONGITUDE` — from `-80.4575` to `-74.8872`.
- `LATITUDE` — from `39.7909` to `42.1104`.
- `FACILITY_U` — such as `www.risedispensaries.com`, `https://www.myherbology.com` or `www.beyond-hello.com`.
- `STREET` — unique on every row, such as `101 N. Centre St`.
- `TELEPHONE_` — such as `814-447-2936`, `412-422-0420` or `484-408-6122`.
- `OPENED_ON` — such as `2/16/2018`, `4/6/2021` or `1/18/2022`.
- `CITY` — such as `Philadelphia`, `Pittsburgh` or `Allentown`.
- `ZIP_CODE` — such as `16066`, `19107` or `15301`.
- `GEOCODING_` — `00` on every row.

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
FROM read_parquet(getvariable('base') || '/health_human_services/pa_medical_marijuana_dispensaries/pa_medical_marijuana_dispensaries.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_medical_marijuana_dispensaries.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-medical-marijuana-dispensaries/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
