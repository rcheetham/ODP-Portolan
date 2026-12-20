# AGENTS.md — PPR Tree Canopy

Guidance for AI agents and LLMs working with this collection.

## Overview

2018 data: This dataset was developed as part of an Urban Tree Canopy (UTC) assessment for Philadelphia,Pennsylvania. It shows how tree canopy changed during the period 2008-2018, highlighting trees that were gained or lost during the 10-year period.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tree_canopy_change/ppr_tree_canopy_change.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one patch of tree canopy. `CLASS_NAME` says whether the canopy was kept, lost or gained from 2008 to 2018.

- `CLASS_NAME` — one of `No Change`, `Loss` or `Gain`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

## Example queries

Rows per `CLASS_NAME`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "CLASS_NAME", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/ppr_tree_canopy_change/ppr_tree_canopy_change.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/ppr_tree_canopy_change/ppr_tree_canopy_change.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`ppr_tree_canopy_change.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-tree-canopy/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
