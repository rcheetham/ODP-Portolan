# AGENTS.md — PA Nursing Homes

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Nursing Homes dataset includes facilities for people who don't need to be in a hospital but can't be cared for at home. When possible, efforts were made to confirm the rooftop location of each nursing home.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_nursing_homes/pa_nursing_homes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `ID` — unique on every row, such as `100502`.
- `LONGITUDE` — from `-80.4917` to `-74.7093`.
- `LATITUDE` — from `39.7341` to `42.1738`.
- `WEBSITE` — such as `https://www.saberhealth.com` or `https://embassyhealthcare.net`.
- `NAME` — unique on every row, such as `1000 Stacie Drive OpCo LLC`.
- `STREET` — such as `3001 LITITZ PIKE`, `1 HEIDELBERG DRIVE` or `1 LONGSDORF WAY`.
- `CITY` — such as `PHILADELPHIA`, `PITTSBURGH` or `ERIE`.
- `ZIP_CODE` — such as `15601`, `17013` or `17543`.
- `COUNTY` — such as `MONTGOMERY`, `ALLEGHENY` or `PHILADELPHIA`.
- `TELEPHONE` — one of `NA`, `2156104901` or `7176285500`. `NA` is most rows.
- `EXEC_NAME` — such as `BRADLEY NORRIS`, `Lorree Levulis` or `MILLARD FREEMAN`.
- `EXEC_EMAIL` — such as `bnorris@bv.org` or `mfreeman@redeemerhealth.org`.
- `CERTAINTY`, `STATE` — each holds one value on every row, so they carry no information.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The rows cover the whole of Pennsylvania. Filter on `COUNTY` or on the geometry to keep Philadelphia.

`TELEPHONE` is `NA` on most rows.

## Example queries

Rows per `TELEPHONE`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "TELEPHONE", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_nursing_homes/pa_nursing_homes.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_nursing_homes/pa_nursing_homes.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_nursing_homes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-nursing-homes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
