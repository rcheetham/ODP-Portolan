# AGENTS.md — Railroad Lines

Guidance for AI agents and LLMs working with this collection.

## Overview

This is one of the planimetric coverages developed as part of the aerial survey project of 1996 and updated using new aerial photography collected between 25 March 2004 and 23 April 2004.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/railroad_lines/railroad_lines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `fcode` — a feature code such as `1700` or `1701`. The source does not define it.
- `source` — `ASC` or `SANBORN`.
- `date_updated` — `1996` or `2004`, as text. It follows `source`.
- `length` — the length from the source.
- `fnode_`, `tnode_` — topology nodes. `lpoly_` and `rpoly_` are `0` on every row.

## Data quality & usage notes

A small number of rows have no geometry. The lines are from 1996 and 2004 and are not current.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT source, fcode, count(*) AS lines
FROM read_parquet(getvariable('base') || '/transportation/railroad_lines/railroad_lines.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`railroad_lines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/railroad-lines/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
