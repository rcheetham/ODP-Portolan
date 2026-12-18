# AGENTS.md — Street Lane Closure Emergency Utility Network

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer shows the Philadelphia Gas Works (PGW) Emergency Utility Network (EUN) with Excavation points.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/lane_closures_utility/lane_closures_utility.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one emergency utility notice from PGW or PECO.

- `permitnumber` — the notice, such as `EUN2469093`. It is unique.
- `permittype`, `purpose` — such as `PGW EUN Excavation`.
- `occupancytype` — `Full` or `Partial`, padded with spaces.
- `effectivedate`, `expirationdate` — text dates in the form `MM/DD/YYYY`.
- `status` — `Current` on every row.
- `srx`, `sry` — the location in the City's projected coordinates. Use `geometry` instead.
- `raindate` — null on every row.

## Data quality & usage notes

Parse the dates with `strptime(effectivedate, '%m/%d/%Y')`. Text order is not date order. Trim `occupancytype`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT permittype, trim(occupancytype) AS occupancy,
       min(strptime(effectivedate, '%m/%d/%Y')) AS earliest
FROM read_parquet(getvariable('base') || '/transportation/lane_closures_utility/lane_closures_utility.parquet')
GROUP BY 1, 2;
```

## Versions

`lane_closures_utility.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-lane-closure-emergency-utility-network/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
