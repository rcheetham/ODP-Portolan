# AGENTS.md — Rain Check Installation Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

Rain Check is a Philadelphia Water Department program that helps residents manage stormwater and beautify their homes.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_rain_check_sites/pwd_rain_check_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that received a stormwater tool through the Rain Check program. `pwd_fiscal_year` is the Water Department fiscal year.

- `pwd_fiscal_year` — such as `FY19`, `FY17` or `FY18`.
- `address` — such as `2917 Dickinson St`, `414 Olive St` or `1417 W Stiles St`.
- `zip_code` — such as `19143`, `19119` or `19128`.
- `tool_installed` — such as `Rain Barrel`, `Downspout Planter` or `Permeable Pavers`. `Rain Barrel` is most rows.
- `council_district` — such as `8`, `4` or `3`.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `council_district`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "council_district", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_rain_check_sites/pwd_rain_check_sites.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_rain_check_sites/pwd_rain_check_sites.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_rain_check_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-rain-check-installation-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
