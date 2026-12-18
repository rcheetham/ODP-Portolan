# AGENTS.md — Department of Records Easements

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon description of use rights for ingress/egress, driveways, alleyways, utilities, drainage and subsurface areas.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/dor_easements/dor_easements.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one easement from the Department of Records.

- `easementtype` — an integer type code. This table has no labels for the codes.
- `recmap` — the registry map sheet, such as `005S06`.
- `axiomaticid` — the record identifier. A few values repeat.
- `comments` — free text, such as a deed identifier. Mostly null.
- `geoid` — null on almost every row.

## Data quality & usage notes

Get the labels for `easementtype` from the source before you name a type.

## Example queries

Easements on one registry map sheet:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT easementtype, count(*) AS easements
FROM read_parquet(getvariable('base') || '/property/dor_easements/dor_easements.parquet')
WHERE recmap = '005S06'
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`dor_easements.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/department-of-records-easement/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
