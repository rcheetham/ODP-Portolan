# AGENTS.md — PPR Boat Launches

Guidance for AI agents and LLMs working with this collection.

## Overview

Boat launches across the city are places where boats (kayaks, canoes, and or motorboats) can be launched onto the Schuylkill River or Delaware River. This dataset identifies the boat launches/ramps located on PPR property or boat launches PPR administers directly.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_boat_launches/ppr_boat_launches.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`ppr_boat_launches.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-boat-launches/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
