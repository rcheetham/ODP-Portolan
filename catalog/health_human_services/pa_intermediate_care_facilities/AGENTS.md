# AGENTS.md — PA Intermediate Care Facilities

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Intermediate Care Facilities dataset includes facilities where care is provided to acute care patients who are medically stable but too unstable to be treated in alternative healthcare settings such as home, ambulatory, or traditional skilled long term care. When possible, efforts were made to confirm the rooftop location of each intermediate care facility.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_intermediate_care_facilities/pa_intermediate_care_facilities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `ID` — unique on every row, such as `01381100`.
- `LONGITUDE` — from `-80.4621` to `-74.7993`.
- `LATITUDE` — from `39.8412` to `42.0859`.
- `NAME` — unique on every row.
- `STREET` — such as `111 ELWYN ROAD`, `2600 WAYLAND ROAD` or `475 MORGAN HIGHWAY`.
- `CITY` — such as `PHILADELPHIA`, `SLIPPERY ROCK` or `CORAOPOLIS`.
- `ZIP_CODE` — such as `16057`, `15108` or `19063`.
- `TELEPHONE` — such as `(215)677-9500` or `(610)891-2447`.
- `COUNTY` — such as `DELAWARE`, `ALLEGHENY` or `BUCKS`.
- `CERTAINTY`, `STATE` — each holds one value on every row, so they carry no information.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The rows cover the whole of Pennsylvania. Filter on `COUNTY` or on the geometry to keep Philadelphia.

## Example queries

Rows per `COUNTY`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "COUNTY", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_intermediate_care_facilities/pa_intermediate_care_facilities.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_intermediate_care_facilities/pa_intermediate_care_facilities.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_intermediate_care_facilities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-intermediate-care-facilities/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
