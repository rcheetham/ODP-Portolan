# AGENTS.md — Zero Fare Trips by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

A table displaying the trips taken by Zero Fare participants by r7 hex bin. Hex bin information: Average area: 1126125 sq feet (0.04 sq miles) Average side length: 659 feet Average diameter: 1317 feet.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/zero_fare_trips_hex/zero_fare_trips_hex.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`zero_fare_trips_hex.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/zero-fare-trips-by-hex/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
