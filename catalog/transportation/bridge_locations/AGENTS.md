# AGENTS.md — Bridge Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer was developed to aid the Bridge Division in maintaining and referencing the bridges of the City of Philadelphia. Examples include: routing trucks with height and weight restrictions through out the city, maintenance, and obtaining bridge number.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/bridge_locations/bridge_locations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one bridge.

- `bridge_num` — the bridge number as text, such as `705` or `S-19`. One value appears twice.
- `carrying` — what the bridge carries, such as `Frankford Elevated Viaduct` or `SEPTA`.
- `over_` — what it crosses.
- `location` — a description, such as `between Sedgley Avenue and Glenwood Avenue`.

## Data quality & usage notes

`city_owned_bridges` covers the bridges that the Streets Department maintains. Their `bridge_num` values match this table.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT carrying, count(*) AS bridges
FROM read_parquet(getvariable('base') || '/transportation/bridge_locations/bridge_locations.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`bridge_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/bridge-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
