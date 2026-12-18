# AGENTS.md — Streets Composite Layer

Guidance for AI agents and LLMs working with this collection.

## Overview

The composite layer is an arc layer, consisting of street centerline arcs, city boundary arcs, generalized rail arcs, generalized hydrography arcs. This is a layer used by many departments to create boundaries.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/streets_composite/streets_composite.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street centerline or boundary line.

- `target_fid` — the feature. It is unique.
- `seg_id`, `f_name`, `st_code` — the street segment, street name and street code. `0` and a blank name mean that the line follows no street. Almost all nonzero `seg_id` values match `street_centerline`.
- `f_source` — a one-letter source code: `S`, `R`, `H` or `O`. The City does not define the codes.
- `border` — `0` or `1`. The source does not define it.

## Data quality & usage notes

A small number of rows have no geometry and null attributes.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT f_source, border, count(*) AS lines
FROM read_parquet(getvariable('base') || '/transportation/streets_composite/streets_composite.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`streets_composite.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/streets-composite-layer/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
