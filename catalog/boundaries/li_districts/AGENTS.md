# AGENTS.md — Licenses and Inspections Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

District Boundaries for the Department of Licenses & Inspections are pre 2014. Districts Broad refers to the five districts which contain their own district offices and are a method the department uses to assign and analyze work. This collection mirrors the `LI_DISTRICTS` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/li_districts/li_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `DISTRICT` — the district name in upper case: `CENTRAL EAST`, `CENTRAL WEST`, `EAST`, `NORTH`, `SOUTH`.
- `OPS_ADDR`, `OPS_PHONE`, `OPS_EMAIL` — the district's code enforcement office.
- `CONS_ADDR`, `CONS_PHONE`, `CONS_EMAIL` — the district's construction office. Some phone values list several extensions, such as `215-685-0580, 0584`, and some carry trailing spaces.

## Data quality & usage notes

The City states that these L&I district boundaries are from before 2014. `li_districts_broad` is a second district set with different names.

## Example queries

The L&I district that holds City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTRICT, OPS_ADDR, OPS_EMAIL
FROM read_parquet(getvariable('base') || '/boundaries/li_districts/li_districts.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1635, 39.9526));
```

## Versions

`li_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
