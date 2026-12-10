# AGENTS.md — Political Ward Divisions

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of the ward divisions (subunits of wards) in Philadelphia. The first two digits of a four-digit division identifier give the ward.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/political_divisions/political_divisions.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `division_num` — four digits, the ward then the division, both zero-padded: `"0101"` is ward 1, division 1. It is unique per row.
- `short_div_num` — the division part alone, two digits.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Election results and polling places identify precincts by this four-digit code.

Divisions are redrawn from time to time. This collection holds the current lines only.

## Example queries

Find the division that contains a point (City Hall):

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT division_num
FROM read_parquet(getvariable('base') || '/boundaries/political_divisions/political_divisions.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`political_divisions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/political-ward-divisions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
