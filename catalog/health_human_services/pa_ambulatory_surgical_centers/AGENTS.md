# AGENTS.md — PA Ambulatory Surgical Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes location points of Pennsylvania ambulatory surgical centers, facilities for surgeries to be performed on a person who is admitted to and discharged from the location on the same day.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_ambulatory_surgical_centers/pa_ambulatory_surgical_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `WEBSITE` — such as `https://www.upmc.com`, `https://usdigestivehealth.com` or `https://www.ahn.org`. Null on some rows.
- `CITY` — such as `PHILADELPHIA`, `PITTSBURGH` or `WYOMISSING`.
- `NAME` — unique on every row, such as `20/20 SURGERY CENTER LLC`.
- `LONGITUDE` — from `-80.4505` to `-74.8064`.
- `COUNTY` — such as `MONTGOMERY`, `ALLEGHENY` or `PHILADELPHIA`.
- `PHONE` — such as `12154622100`, `12157425662` or `16102645199`.
- `STREET` — such as `2412 WEST PASSYUNK AVENUE`, `2603 KEISER BOULEVARD` or `7959 BUSTLETON AVENUE`.
- `LATITUDE` — from `39.7758` to `42.1328`.
- `ID` — unique on every row, such as `01171501`.
- `ZIP_CODE` — such as `19610`, `19004` or `19087`.
- `CERTAINTY` — `00` on every row.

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
FROM read_parquet(getvariable('base') || '/health_human_services/pa_ambulatory_surgical_centers/pa_ambulatory_surgical_centers.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_ambulatory_surgical_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-ambulatory-surgical-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
