# AGENTS.md — Political Wards

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of the wards (political units) of Philadelphia, developed by the Office of the City Commissioners. Each ward contains no fewer than 10 and no more than 50 divisions.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/political_wards/political_wards.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ward_num` — the ward number as a **string** without a leading zero, `"1"` through `"66"`. Cast it to an integer to sort.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Ward divisions nest inside wards. The first two digits of `political_divisions.division_num` are the ward, zero-padded.

## Example queries

Divisions per ward:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT w.ward_num::INT AS ward, count(*) AS divisions
FROM read_parquet(getvariable('base') || '/boundaries/political_wards/political_wards.parquet') w
JOIN read_parquet(getvariable('base') || '/boundaries/political_divisions/political_divisions.parquet') d
  ON lpad(w.ward_num, 2, '0') = left(d.division_num, 2)
GROUP BY 1 ORDER BY 1;
```

## Versions

`political_wards.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/political-wards/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
