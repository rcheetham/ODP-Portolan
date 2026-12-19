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

## Versions

`residential_parking_permits_by_district.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/active-residential-parking-permits-by-district/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
