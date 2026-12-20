# AGENTS.md — Active Residential Parking Permits by District

Guidance for AI agents and LLMs working with this collection.

## Overview

The number of active residential parking permits in each residential permit parking district.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/residential_parking_permits_by_district/residential_parking_permits_by_district.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

This is a table. Its `the_geom` columns are null on every row.

- `district` — unique on every row, such as `1`.
- `total_permits` — unique on every row, such as `12`.
- `the_geom`, `the_geom_webmercator` — null on every row.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

## Versions

`residential_parking_permits_by_district.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/active-residential-parking-permits-by-district/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
