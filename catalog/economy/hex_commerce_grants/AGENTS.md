# AGENTS.md — Commerce Grants by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

Count of Commerce grants aggregated using H3 resolution 9 hex bins for visualization for Philly Stat 360. Commerce grants include: -Philadelphia Business Lending Network Incentive Grant Program -Catalyst Fund -Quality Jobs Program -Fair Chance Hiring Initiative -Neighborhood Funding Stream Program Hex bin information: Average area: 1126125 sq feet (0.04 sq miles) Average side length: 659 feet Average diameter: 1317 feet.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_grants/hex_commerce_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`hex_commerce_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/commerce-grants-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
