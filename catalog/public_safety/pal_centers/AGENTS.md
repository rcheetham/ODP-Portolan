# AGENTS.md — Police Athletic League (PAL) Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

This data was developed for cartographic use -- specifically, as reference information for the Police Athletic League.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/pal_centers/pal_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `center_nam` — the Police Athletic League center. Some values end with spaces.
- `center_own` — the owner of the building, such as `DEPT OF REC` or `PAL OWNED`.
- `address`, `telephone` — contact details.
- `director` — the director, followed by a number such as `#4745`.
- `district` — the police district as a decimal number, such as `22.0`.
- `division` — the police division, such as `CPD`.
- `id`, `center_num`, `x_coord`, `y_coord` — null on every row.

## Data quality & usage notes

Pad `district` to two characters for a join to `police_districts.dist_numc`: `lpad(district::int::varchar, 2, '0')`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT division, count(*) AS centers
FROM read_parquet(getvariable('base') || '/public_safety/pal_centers/pal_centers.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`pal_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/police-athletic-league-pal-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
