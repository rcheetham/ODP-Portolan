# AGENTS.md — Polling Places

Guidance for AI agents and LLMs working with this collection.

## Overview

"The locations of polling places in Philadelphia, along with parking code and building accessibility code attribute markers. Data is originally provided by the Philadelphia City Commissioners."

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/polling_places/polling_places.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `precinct` — four digits: the ward and the division, each padded to two digits. Every value matches `division_num` in `political_divisions`.
- `ward`, `division` — the same numbers as integers.
- `placename`, `street_address`, `zip_code` — the polling place. One place serves several divisions.
- `accessibility_code`, `parking_code` — single-letter codes. The source page names them "building accessibility code" and "parking code" markers and does not list the letters.
- `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

One row is one division. Count distinct `placename` and `street_address` to count polling places.

## Example queries

Divisions served by each polling place:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT placename, street_address, count(*) AS divisions
FROM read_parquet(getvariable('base') || '/elections_politics/polling_places/polling_places.parquet')
GROUP BY ALL ORDER BY 3 DESC LIMIT 10;
```

Each division polygon with its polling place:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.division_num, p.placename, p.street_address
FROM read_parquet(getvariable('base') || '/boundaries/political_divisions/political_divisions.parquet') d
JOIN read_parquet(getvariable('base') || '/elections_politics/polling_places/polling_places.parquet') p ON p.precinct = d.division_num
LIMIT 10;
```

## Versions

`polling_places.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is continuously updated ([source](https://opendataphilly.org/datasets/polling-places/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
