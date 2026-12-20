# AGENTS.md — Philadelphia Universities and Colleges

Guidance for AI agents and LLMs working with this collection.

## Overview

The purpose of this dataset is to provide the geographic locations of the college and universities in Philadelphia along with their attribute data attached to each polygon.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/universities_colleges/universities_colleges.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one polygon of a university or college. A university has many rows, often one per building.

- `address` — such as `3401 GRAYS FERRY AVE`, `1701 LINDLEY AVE` or `3243 W SCHOOL HOUSE LN`.
- `university_name` — such as `University of Pennsylvania`, `Drexel University` or `Thomas Jefferson University`.
- `building_name` — such as `Pennovation Works`, `Facilities Management - Ditmar` or `Carriage House`. Null on some rows.
- `type` — one of `Private` or `Public`. `Private` is most rows.
- `sub_type` — such as `Four year college`, `Graduate Institution` or `Two year college`. `Four year college` is most rows.
- `pin` — from `1001070459` to `1001686669`. Null on most rows.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

## Example queries

Rows per `sub_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "sub_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/property/universities_colleges/universities_colleges.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/property/universities_colleges/universities_colleges.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`universities_colleges.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/philadelphia-universities-and-colleges/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
