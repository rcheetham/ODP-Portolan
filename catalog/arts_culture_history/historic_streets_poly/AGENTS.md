# AGENTS.md — Historic Streets (areas)

Guidance for AI agents and LLMs working with this collection.

## Overview

To map older streets with historical value in the City of Philadelphia. This collection mirrors the `Historic_Streets_Poly` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/historic_streets_poly/historic_streets_poly.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is a 20-foot buffer around one historic street segment.

- `seg_id` — the street segment, stored as a decimal number. Almost all match `seg_id` in `historic_streets`.
- `on_street`, `from_stree`, `to_street`, `st_code`, `oneway`, `class` — as in `historic_streets`.
- `responsibl` — a single space on most rows. Use `historic_streets` for this value.
- `buff_dist` — `20.0` on every row, the buffer distance in feet.
- `orig_fid` — the feature number in the source of the buffer.
- `l_hundred`, `r_hundred`, `blocknumbe`, `primaryroa`, `gis_street` — null on every row.

## Data quality & usage notes

Cast `seg_id` to an integer before a join. Get the paving material from `historic_streets`.

## Example queries

Buffers with their paving material:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT p.on_street, l.primaryroa, ST_Area(p.geometry) AS area_deg2
FROM read_parquet(getvariable('base') || '/arts_culture_history/historic_streets_poly/historic_streets_poly.parquet') p
JOIN read_parquet(getvariable('base') || '/arts_culture_history/historic_streets/historic_streets.parquet') l
  ON l.seg_id = p.seg_id::int
LIMIT 5;
```

## Versions

`historic_streets_poly.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/historic-streets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
