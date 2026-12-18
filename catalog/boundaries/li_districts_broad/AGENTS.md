# AGENTS.md — Licenses and Inspections Districts (broad)

Guidance for AI agents and LLMs working with this collection.

## Overview

District Boundaries for the Department of Licenses & Inspections are pre 2014. Districts Broad refers to the five districts which contain their own district offices and are a method the department uses to assign and analyze work. This collection mirrors the `DISTRICTS_BROAD` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/li_districts_broad/li_districts_broad.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `DISTRICT` — the district name in mixed case, such as `Central`, `North Cent`, `West`.
- `PHONE`, `ADDRESS` — the district office.
- `ID` — always null.

## Data quality & usage notes

The City states that these L&I district boundaries are from before 2014. The "broad" districts are the ones with their own district offices. Their names do not match `li_districts`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTRICT, ADDRESS, PHONE
FROM read_parquet(getvariable('base') || '/boundaries/li_districts_broad/li_districts_broad.parquet')
ORDER BY DISTRICT;
```

## Versions

`li_districts_broad.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
