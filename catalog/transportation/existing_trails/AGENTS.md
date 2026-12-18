# AGENTS.md — Existing Trails

Guidance for AI agents and LLMs working with this collection.

## Overview

Contains an inventory of all know road bikeable trails in Philadelphia, as compiled for the 2013 Philadelphia Trail Master Plan. This feature class was used to create maps, graphics, and inform analysis as part of the Philadelphia Trail Master Plan, adopted by the Planning Commission in July 2013.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/existing_trails/existing_trails.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name` — the trail, such as `Schuylkill River Trail`. A name can have more than one line.
- `type`, `type2`, `type_3` — the facility type, such as `Trail`, `Sidepath` or `Bridge`, at three levels of detail.
- `material` — such as `Asphalt` or `Concrete`. `paved` — `Y` or `N`.
- `width` — the width in feet. `0` on most rows.
- `limits` — the trail ends, such as `Ellen St to Penn Treaty`. A single space on most rows.
- `entity_tra` — the owner, such as `PPR`, `Streets` or `DRWC`.
- `mileage` — the length in miles.

## Data quality & usage notes

A `width` of `0` means that the width is not recorded.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT name, round(sum(mileage), 2) AS miles
FROM read_parquet(getvariable('base') || '/transportation/existing_trails/existing_trails.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`existing_trails.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/existing-trails/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
