# AGENTS.md — FEMA Flood Plain (100-year, 2007)

Guidance for AI agents and LLMs working with this collection.

## Overview

Federal Emergency Management Administration (FEMA) data clipped to Philadelphia. Please note, FEMA is moving away from solely using '100-year' and '500-year' flood terminology by emphasizing the more accurate and technical phrase '1-percent annual chance flood' for a 100-year flood and '0.2-percent annual chance flood' for a 500-year flood, focusing on the probability of occurrence rather than the time frame implied by the 'year' designation. This collection mirrors the `FEMA_100_Flood_Plain_2007` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/fema_100_flood_plain_2007/fema_100_flood_plain_2007.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one flood hazard area from the FEMA flood insurance rate map. `fld_zone` is the FEMA zone.

- `perimeter` — from `64.9749` to `467514`.
- `fp100_` — unique on every row, such as `2`.
- `fp100_id` — from `0` to `890`.
- `fld_ar_id` — such as `102` or `103`.
- `fld_zone` — such as `AE` or `A`. `AE` is most rows.
- `floodway` — such as `FLOODWAY`.
- `sfha_tf` — such as `T`. `T` is most rows.
- `v_datum` — such as `NGVD29`.
- `len_unit` — such as `FEET`.
- `source_cit` — such as `FIS1`. `FIS1` is most rows.
- `depth` — one of `-9999` or `0`. `-9999` is most rows.
- `velocity` — one of `-9999` or `0`. `-9999` is most rows.
- `bfe_revert` — one of `-9999` or `0`. `-9999` is most rows.
- `dep_revert` — one of `-9999` or `0`. `-9999` is most rows.
- `static_bfe` — such as `-9999`, `0` or `10`. `-9999` is most rows.
- `vel_unit`, `ar_revert`, `hydro_id`, `cst_mdl_id` — each holds one value on every row, so they carry no information.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

`static_bfe` is `-9999` where no base flood elevation is set. Treat it as null.

## Example queries

Rows per `fld_zone`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "fld_zone", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/fema_100_flood_plain_2007/fema_100_flood_plain_2007.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/fema_100_flood_plain_2007/fema_100_flood_plain_2007.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`fema_100_flood_plain_2007.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as released by fema ([source](https://opendataphilly.org/datasets/fema-flood-plain/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
