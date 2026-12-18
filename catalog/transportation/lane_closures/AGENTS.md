# AGENTS.md — Street Lane Closures

Guidance for AI agents and LLMs working with this collection.

## Overview

Street lane closures for general public use. This is the master layer depicting the Lane Closures due to permitted road work.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/lane_closures/lane_closures.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment under a permit that closes a lane, a street or a footway.

- `permitnumber` — the permit. A permit can cover many segments.
- `permittype` — such as `Utility Work Excavation` or `Banner Installation`.
- `type` — such as `CLOSURE PERMIT`, `PWD` or `PAVING`.
- `occupancytype` — `Partial Closure`, `Full Closure` or `Footway`.
- `purpose` — free text. Some values have line breaks or trailing spaces.
- `status` — `Current` or `Future`.
- `seg_id` — the street segment, as text. It matches `seg_id` in `street_centerline` on every row.
- `address` — the block, in the form `<hundred> block of <street>`.
- `effectivedate`, `expirationdate`, `raindate` — the permit dates. Some expiration dates are far in the future.

## Data quality & usage notes

The table holds only current and future closures. Each refresh replaces it, so the archive in `versions/` is the only history.

## Example queries

Full closures by permit type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT permittype, count(DISTINCT permitnumber) AS permits, count(*) AS segments
FROM read_parquet(getvariable('base') || '/transportation/lane_closures/lane_closures.parquet')
WHERE occupancytype = 'Full Closure'
GROUP BY 1 ORDER BY 3 DESC;
```

## Versions

`lane_closures.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-lane-closures/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
