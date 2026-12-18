# AGENTS.md — Big Belly Waste Baskets (Trash Bins)

Guidance for AI agents and LLMs working with this collection.

## Overview

Big Belly brand waste baskets maintained/collected by the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/big_belly_baskets/big_belly_baskets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one Big Belly solar trash compactor.

- `serialnumber` — the unit serial number, stored as a decimal number. It is unique.
- `description` — the location, such as `B St & Lehigh, SW`. Some locations have more than one unit, and some are empty.
- `first_in_service` — null on every row.

## Data quality & usage notes

Many `wire_baskets.address` values equal a `description` here, so the two tables share a location naming system.

## Example queries

Locations with the most units:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT description, count(*) AS units
FROM read_parquet(getvariable('base') || '/environment/big_belly_baskets/big_belly_baskets.parquet')
WHERE trim(description) <> ''
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`big_belly_baskets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/big-belly-waste-baskets-trash-bins/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
