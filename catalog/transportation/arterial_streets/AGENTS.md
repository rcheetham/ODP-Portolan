# AGENTS.md — Arterial Streets

Guidance for AI agents and LLMs working with this collection.

## Overview

The Arterial layer was developed to aid various city agencies with planning, organizing, and maintaining the streets of the City of Philadelphia. These agencies include PWD, PCPC, Police, BRT, Health, etc.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/arterial_streets/arterial_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street centerline segment on an arterial street.

- `seg_id` — the segment. It is unique, and it matches `seg_id` in `street_centerline` on every row.
- `stname` — the full street name, such as `E ROOSEVELT BLVD`. `pre_dir`, `st_name`, `st_type` and `suf_dir` are its parts. A single space means an empty part.
- `st_code` — the City street code.
- `class` — `2` or `3`. `responsibility` — such as `STATE`, `FAM` or `CITY`.
- `oneway` — `B` for both ways, `FT` or `TF` for one way along or against the line direction.
- `l_f_add`, `l_t_add`, `r_f_add`, `r_t_add` — the address ranges on the left and right sides. `l_hundred`, `r_hundred` — the hundred blocks.
- `zip_left`, `zip_right` — the ZIP Codes on each side. `88888` is a placeholder, not a ZIP Code.
- `length` — the segment length from the source.
- `update_`, `newsegdate`, `multi_rep`, `addstcode` — editing fields from the centerline.
- `streetcl_`, `streetcl_id`, `facilityid`, `location`, `warrantydate`, `condition`, `conditiondate` — null on every row.

## Example queries

Arterial miles by maintaining agency:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT responsibility, round(sum(length) / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/arterial_streets/arterial_streets.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`arterial_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/arterial-streets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
