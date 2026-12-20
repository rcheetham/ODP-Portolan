# AGENTS.md — PA Physical Speech Therapy Facilities

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Physical Speech Therapy Facilities dataset includes facilities where the assessment and treatment for communication problems and speech disorders are performed. When possible, efforts were made to confirm the rooftop location of each physical speech therapists.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_physical_speech_therapy/pa_physical_speech_therapy.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `FACILITY_I` — unique on every row, such as `651799`.
- `LONGITUDE` — from `-80.3667` to `-74.9091`.
- `LATITUDE` — from `39.8252` to `42.1318`.
- `FACILITY_U` — such as `https://www.novacare.com`, `https://www.getpowerback.com` or `https://www.selectphysicaltherapy.com`.
- `NAME` — such as `NOVACARE REHABILITATION`, `POWERBACK REHABILITATION` or `NOVACARE OUTPATIENT REHABILITATION`.
- `SYREET` — unique on every row, such as `1012 WATER STREET`.
- `CITY` — such as `PITTSBURGH`, `DUNCANSVILLE` or `ERIE`.
- `ZIP_CODE` — from `15001` to `19606`.
- `COUNTY` — such as `ALLEGHENY`, `BLAIR` or `BUCKS`.
- `TELEPHONE` — unique on every row, such as `(215)340-2322`.
- `GEOCODING_`, `STATE` — each holds one value on every row, so they carry no information.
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
FROM read_parquet(getvariable('base') || '/health_human_services/pa_physical_speech_therapy/pa_physical_speech_therapy.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_physical_speech_therapy.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-physical-speech-therapy-facilities/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
