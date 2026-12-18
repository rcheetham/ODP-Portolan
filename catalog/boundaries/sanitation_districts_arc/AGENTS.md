# AGENTS.md — Sanitation Districts (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of city sanitation districts. Collection areas are subdivisions of districts. This collection mirrors the `Sanitation_Districts_arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/sanitation_districts_arc/sanitation_districts_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `sandis` — the district the line belongs to. It is blank (`' '`) on every line where `border` is `1`, and on some other lines.
- `border` — `1` on a line that is a district border, else `0`.
- `seg_id`, `f_name`, `st_code` — the street centerline segment, street name and street code the line follows. `0` and a blank name mean the line follows no street. Almost every nonzero `seg_id` joins to `street_centerline.seg_id`.
- `f_source` — a one-letter source code: `S`, `H`, `O`, `R`, or blank. The City does not define the codes.
- `shape_leng` — length from the publisher's projected data, in feet. It is `0.0` on some lines.

## Example queries

District border lines per street:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT f_name, count(*) AS lines
FROM read_parquet(getvariable('base') || '/boundaries/sanitation_districts_arc/sanitation_districts_arc.parquet')
WHERE border = 1 AND trim(f_name) <> ''
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`sanitation_districts_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
