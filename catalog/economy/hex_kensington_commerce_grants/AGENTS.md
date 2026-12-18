# AGENTS.md — Kensington Commerce Grants by Hex Bin

Guidance for AI agents and LLMs working with this collection.

## Overview

The dollar amount and count of three types of Commerce grants aggregated by resolution 9 hex bins in Kensington area, including storefront grants, business growth grants, and safety and emergency grants. The dataset is used for the 'Economic Opportunities' tab on the Kensington Dashboard.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hex_kensington_commerce_grants/hex_kensington_commerce_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`hex_kensington_commerce_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/kensington-commerce-grants-by-hex/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
