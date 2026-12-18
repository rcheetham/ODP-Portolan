# AGENTS.md — Vending Regulations

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset shows areas where vending activity is regulated by Chapter 9 of the Philadelphia Code: Street Vendors, Sidewalk Vendors in Center City, Sidewalk Sales, and Sidewalk Vendors in Neighborhood Business Districts. These regulations include information regarding the locations of vending prohibitions, exceptions to vending prohibitions, and neighborhood business districts (AKA special vending districts).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/vending_regulations/vending_regulations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`vending_regulations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vending-regulations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
