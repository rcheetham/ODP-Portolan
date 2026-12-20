# AGENTS.md — PA Drug Alcohol Treatment Facilities

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Drug Alcohol Treatment Facilities dataset includes facilities that specialize in the evaluation and treatment of drug addiction, alcoholism and associated disorders. When possible, efforts were made to confirm the rooftop location of each drug and alcohol treatment facility.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_drug_alcohol_treatment/pa_drug_alcohol_treatment.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `FID_` — unique on every row, such as `1`.
- `Longitude` — from `-80.4926` to `-74.7867`.
- `Latitude` — from `39.7224` to `42.1652`.
- `FACILITY_I` — such as `107024` or `547023`.
- `FACILITY_N` — such as `GAUDENZIA, INC.`, `HIGH FOCUS CENTERS` or `ETHOS TREATMENT LLC`.
- `STREET` — such as `801 WEST GIRARD AVENUE`, `1037 COMPASS CIRCLE` or `100 YEARSLEY MILL ROAD`.
- `STREET_2` — such as `SUITE 100` or `Suite 3`.
- `CITY_OR_BO` — such as `PHILADELPHIA`, `PITTSBURGH` or `HARRISBURG`.
- `ZIP_CODE` — from `15001` to `19611`.
- `TELEPHONE_` — such as `(267)669-0300`, `(724)396-1510` or `(855)687-2410`.
- `COUNTY` — such as `PHILADELPHIA`, `ALLEGHENY` or `BUCKS`.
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
FROM read_parquet(getvariable('base') || '/health_human_services/pa_drug_alcohol_treatment/pa_drug_alcohol_treatment.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_drug_alcohol_treatment.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-drug-alcohol-treatment-facilities/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
