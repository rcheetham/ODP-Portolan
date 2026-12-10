# AGENTS.md — Historic Streams (lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia streams as mapped by Charles Ellet in 1842, and a previous study of historic streams by the Philadelphia Water Department. This collection holds the stream lines.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/historic_streams_arc/historic_streams_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name` — the stream name. Most tributaries are `"unnamed trib to ..."`. The publisher's names are truncated, such as `"Wissahiccon Cree"`.
- `source` — `"1842 Ellet section 1"` through section 6, or `"PWD Historic Streams GeoData"`.
- `miles` — segment length in miles, from the publisher.

## Data quality & usage notes

The lines record where streams ran in 1842 or in the Water Department's study.

## Example queries

Mapped length by source:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT source, round(sum(miles), 1) AS miles
FROM read_parquet(getvariable('base') || '/environment/historic_streams_arc/historic_streams_arc.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`historic_streams_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/historic-streams/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
