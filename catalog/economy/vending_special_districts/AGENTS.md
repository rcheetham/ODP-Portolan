# AGENTS.md — Special Vending Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Districts with special sidewalk vending rules under Chapter 9 of The Philadelphia Code: Sidewalk Vendors in Center City, and Sidewalk Vendors in Neighborhood Business Districts.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/vending_special_districts/vending_special_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `neigh_busi` — the district name, such as `University City District`. One name has the misspelling `Buisness`.
- `code_ref` — the code section for the district.
- `location` — the same rule text on every row. It says that vending in a special vending district requires City approval.
- `code_section_link` — the same old code library URL on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT neigh_busi, code_ref
FROM read_parquet(getvariable('base') || '/economy/vending_special_districts/vending_special_districts.parquet')
ORDER BY 1;
```

## Versions

`vending_special_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/special-vending-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
