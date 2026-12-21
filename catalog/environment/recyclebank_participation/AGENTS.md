# AGENTS.md — RecycleBank Participation

Guidance for AI agents and LLMs working with this collection.

## Overview

Please note that the RecyleBank Program no longer exists, therefore this dataset has been archived, and will not be updated, but remains for historical analysis purposes. Dataset shows the count of residents participating in the RecycleBank program by street segment in 2015.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/recyclebank_participation/recyclebank_participation.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one street block with RecycleBank customers. `custcount` is the number of customers. `seg_id` is the Street Centerline segment id. The source says the program no longer exists.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `l_hundred` — from `0` to `37200`.
- `stname` — such as `FRANKFORD AVE`, `JACKSON ST` or `GERMANTOWN AVE`.
- `seg_id` — unique on every row, such as `100009`.
- `custcount` — from `1` to `42`.
- `lat` — from `39.8894` to `40.137`.
- `lon` — from `-75.2736` to `-74.9609`.
- `location` — unique on every row, such as `(39.88941034103582, -75.1757942243036)`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/recyclebank_participation/recyclebank_participation.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`recyclebank_participation.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/recyclebank-participation/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
