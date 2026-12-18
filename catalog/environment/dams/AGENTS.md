# AGENTS.md — Dams

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer shows point representation of all the dams in Philadelphia with latitude and longitude coordinates.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/dams/dams.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `DAM_NAME` — the dam, such as `VEREE ROAD`. It is unique.
- `DAM_NO` — the dam number, such as `51-013`. It is unique.
- `CLASS` — the class, such as `B-1` or `C-3`.
- `HIGH_HAZ` — `Yes` or `No`.
- `PERMITTEE` — the permit holder, such as `CITY OF PHILADELPHIA`.
- `STREAM` — the stream, such as `WISSAHICKON CREEK`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DAM_NAME, CLASS, STREAM
FROM read_parquet(getvariable('base') || '/environment/dams/dams.parquet')
WHERE HIGH_HAZ = 'Yes';
```

## Versions

`dams.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/dams/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
