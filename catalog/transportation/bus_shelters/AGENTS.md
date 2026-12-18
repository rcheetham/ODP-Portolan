# AGENTS.md — Bus Shelters

Guidance for AI agents and LLMs working with this collection.

## Overview

This is a point dataset of bus transit shelters installed and maintained by the City of Philadelphia, in partnership with Intersection Media.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/bus_shelters/bus_shelters.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `site` — the shelter location, such as `Chestnut St & 37th St - Shelter ...`. It is unique.
- `siteid` — the shelter, such as `pa-001452`. It is unique.
- `stopid` — the transit stop ID as text. Some are blank, and some carry a `SEPTA` prefix.
- `productgroup` — `Static` or `Digital`.
- `lat`, `long` — the location as numbers.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT productgroup, count(*) AS shelters
FROM read_parquet(getvariable('base') || '/transportation/bus_shelters/bus_shelters.parquet')
GROUP BY 1;
```

## Versions

`bus_shelters.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/bus-shelters/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
