# AGENTS.md — PPR Spraygrounds

Guidance for AI agents and LLMs working with this collection.

## Overview

The location of spraygrounds in Philadelphia run by Parks and Recreation.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_spraygrounds/ppr_spraygrounds.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `park_name` — the park.
- `spray_type` — `SPRAYGROUND` or `SPRINKLER`.
- `spray_status` — `ACTIVE`, `INACTIVE` or `UNKNOWN`.
- `date_installed` — the install date. Null on some rows.
- `comments` — notes, mostly empty.
- `data_source` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT spray_type, spray_status, count(*) AS sites
FROM read_parquet(getvariable('base') || '/environment/ppr_spraygrounds/ppr_spraygrounds.parquet')
GROUP BY 1, 2;
```

## Versions

`ppr_spraygrounds.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-spraygrounds/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
