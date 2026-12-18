# AGENTS.md — Vending Prohibited Streets

Guidance for AI agents and LLMs working with this collection.

## Overview

Streets where vending is prohibited. Used citywide as base layer for many purposes/applications.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/vending_prohibited_streets/vending_prohibited_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `stname` — the street with its type, such as `CASTOR AVE`. `name` is the street name alone. `st_type` is the type.
- `st_side` — the side where vending is prohibited, such as `BOTH`, `BOTH(ND)` or `SOUTH`.
- `code_ref` — the section of the Philadelphia Code, in the form `9-203(7)(O)(.9)`.
- `code__section_link` — a link to the code library, on either `codelibrary.amlegal.com` or the older `library.amlegal.com`.
- `area_1` — the limits of the prohibition, such as `54TH WARD`.
- `cross_ref`, `remarks` — extra references and notes. Most are null or a single space.

## Data quality & usage notes

- Many lines share one `code_ref` that covers a whole ward.
- `vending_regulations` is a newer layer of the same code sections. Its `code_ref` starts with `§` and puts a period after the section number, so the two do not join as text.

## Example queries

The code sections with the most street segments:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT code_ref, any_value(area_1) AS area, count(*) AS segments
FROM read_parquet(getvariable('base') || '/economy/vending_prohibited_streets/vending_prohibited_streets.parquet')
GROUP BY 1 ORDER BY 3 DESC LIMIT 5;
```

## Versions

`vending_prohibited_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vending-prohibited-streets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
