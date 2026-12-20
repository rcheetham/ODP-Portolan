# AGENTS.md — Parks & Recreation Districts (2011)

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon boundaries of Philadelphia Parks and Recreation (PPR) operational districts as established by PPR's GIS staff and reviewed, revised, and approved by PPR's executive staff. These boundaries were revised from boundaries that were in place in prior years. This collection mirrors the `PPR_Districts_2011` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/ppr_districts_2011/ppr_districts_2011.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one operational district of Parks & Recreation in that year.

- `DISTRICT` — unique on every row, such as `1`.
- `REGION` — one of `NORTH` or `SOUTH`.
- `REGIONS` — such as `1`, `2` or `3`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

Rows per `DISTRICT`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "DISTRICT", count(*) AS n
FROM read_parquet(getvariable('base') || '/boundaries/ppr_districts_2011/ppr_districts_2011.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "DISTRICT", "REGION"
FROM read_parquet(getvariable('base') || '/boundaries/ppr_districts_2011/ppr_districts_2011.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`ppr_districts_2011.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/parks-recreation-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
