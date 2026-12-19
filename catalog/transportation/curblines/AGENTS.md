# AGENTS.md — Curbs (lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data includes curb edges with cartways and curb edges without cartways to represent travelways within the City of Philadelphia and it aids in placement of street centerline. This collection mirrors the `curblines` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/curblines/curblines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one curb line.

- `CL_ID` — the curb line. A few values repeat.
- `FCODE` — a feature code such as `1000`, `1001` or `1002`. The City metadata catalog defines `1001` as hidden, and codes from `1010` to `1032` as concrete islands, shoulders and grass islands on state, FAM and City routes. It does not define `1000` or `1002`.
- `UPDATE_` — the last edit. Null on most rows.
- `FNODE_`, `TNODE_`, `LPOLY_`, `RPOLY_`, `LENGTH`, `CURBS_`, `CURBS_ID`, `ADD_DATE`, `CHG_SRC` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT FCODE, count(*) AS lines
FROM read_parquet(getvariable('base') || '/transportation/curblines/curblines.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`curblines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is quarterly ([source](https://opendataphilly.org/datasets/curbs/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
