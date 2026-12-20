# AGENTS.md — Stormwater Outfalls

Guidance for AI agents and LLMs working with this collection.

## Overview

This point layer contains all the stormwater outfalls. The Purpose of this data is to describe the asset both locationally and via its attributes which are extensive for a GIS dataset and which are maintained.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_stormwater_outfalls/pwd_stormwater_outfalls.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `monthday_installed` — such as `1_1`, `9_10` or `9_21`. Null on some rows.
- `year_installed` — from `1888` to `9999`. Null on some rows.
- `owner` — such as `PWD`, `UNK` or `PRIV`. `PWD` is most rows.
- `rotation` — from `0` to `360`. Null on some rows.
- `subtype` — such as `1`, `6` or `12`. `1` is most rows.
- `symbolgroup` — such as `OutflowWithApron`, `Inlet` or `Node`. `OutflowWithApron` is most rows. Null on some rows.
- `x_coord` — from `-75.2798` to `-74.9571`.
- `y_coord` — from `39.8572` to `40.1376`.
- `outfall_type` — one of `SEP`, `COM` or `PLT`. `SEP` is most rows. Null on some rows.
- `facilityid` — unique on every row, such as `0021e58f-fc3e-4123-86cd-4ba2704a8bcd`.
- `system` — `STORM` on every row.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

`year_installed` is `9999` on some rows. It is a placeholder for an unknown year.

## Example queries

Rows per `owner`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "owner", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_stormwater_outfalls/pwd_stormwater_outfalls.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_stormwater_outfalls/pwd_stormwater_outfalls.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_stormwater_outfalls.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-stormwater-outfalls/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
