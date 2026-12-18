# AGENTS.md — Non-Thru Streets for Trucks

Guidance for AI agents and LLMs working with this collection.

## Overview

To map streets with no through trucks in the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/no_thru_trucks/no_thru_trucks.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment where through trucks are not allowed.

- `seg_id` — the street segment. It matches `seg_id` in `street_centerline` on every row. A few repeat.
- `stname`, `on_` — the street. `st_name` is the name alone.
- `from_`, `to_` — the cross streets at the ends of the restriction.
- `year` — the year of the restriction, as text. Null on some rows.
- `st_code`, `oneway` — from the street centerline.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT stname, count(*) AS segments
FROM read_parquet(getvariable('base') || '/transportation/no_thru_trucks/no_thru_trucks.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`no_thru_trucks.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/non-thru-streets-for-trucks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
