# AGENTS.md — City Council Districts (2000)

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia City Council district boundaries as the city publishes them for 2000. The current districts are in `council_districts_2024`.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/council_districts_2000/council_districts_2000.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `DIST_NUM` — district number as a **string**, `"1"` through `"10"`.
- `AREA` — null on every row.
- `PERIMETER` — from the publisher's original projected data. The unit is not documented.
- `CNCLPNDLT_`, `CNCLPNDLT_ID` — internal ids from the source coverage. They are not district numbers.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Each council vintage names its district column differently. See `council_districts_2016`.

## Example queries

How much did each district's area change between 2000 and 2016? Compare the shapes, not the stored areas:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT a.DIST_NUM AS district,
  round(ST_Area(ST_Transform(a.geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 27878400, 2) AS sq_mi_2000,
  round(ST_Area(ST_Transform(b.geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 27878400, 2) AS sq_mi_2016
FROM read_parquet(getvariable('base') || '/boundaries/council_districts_2000/council_districts_2000.parquet') a
JOIN read_parquet(getvariable('base') || '/boundaries/council_districts_2016/council_districts_2016.parquet') b ON a.DIST_NUM = b.DISTRICT
ORDER BY a.DIST_NUM::INT;
```

## Versions

`council_districts_2000.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-council-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
