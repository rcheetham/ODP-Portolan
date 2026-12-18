# AGENTS.md — Highway Districts (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

Please note that the dataset below is a snapshot of data captured at one time and does not receive regular updates. The Highway Districts dataset shows the boundaries of highway districts used for managing maintenance of roads. This collection mirrors the `Highway_Districts_arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/highway_districts_arc/highway_districts_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one piece of a highway district boundary.

- `district` — the district the line belongs to, as text. It is a single space on every line where `border` is `1`, and never otherwise.
- `border` — `0` or `1`.
- `seg_id`, `f_name`, `st_code` — the street centerline segment, street name and street code that the line follows. `0` and a blank name mean that the line follows no street.
- `f_source` — a one-letter source code: `S`, `H`, `O`, `R`, or blank. The City does not define the codes.
- `fid_1` — a feature number from the source.
- `shape_leng` — the length from the source, in feet.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT district, count(*) AS lines
FROM read_parquet(getvariable('base') || '/transportation/highway_districts_arc/highway_districts_arc.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`highway_districts_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/highway-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
