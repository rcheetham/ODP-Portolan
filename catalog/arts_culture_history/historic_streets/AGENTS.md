# AGENTS.md — Historic Streets (lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

To map older streets with historical value in the City of Philadelphia. This collection mirrors the `Historic_Streets` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/historic_streets/historic_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment with historic paving.

- `seg_id` — the street segment. It is unique, and it matches `seg_id` in `street_centerline` on every row.
- `on_street`, `from_stree`, `to_street` — the street and the cross streets at each end.
- `st_code` — the City street code.
- `primaryroa` — the paving material, such as `Granite Block`, `Red Brick` or `Blue Glazed Brick`.
- `responsibl` — who maintains the street, such as `CITY`, `STATE` or `PRIVATE`.
- `oneway`, `class`, `l_hundred`, `blocknumbe` — copied from the street centerline.
- `gis_street`, `r_hundred` — null on every row.

## Data quality & usage notes

`historic_streets_poly` holds the same segments as 20-foot buffers. Use this layer for the paving material, because the polygon layer does not carry it.

## Example queries

Segments for each paving material:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT primaryroa, count(*) AS segments
FROM read_parquet(getvariable('base') || '/arts_culture_history/historic_streets/historic_streets.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`historic_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/historic-streets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
