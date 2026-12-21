# AGENTS.md — Residential Parking Permit Blocks

Guidance for AI agents and LLMs working with this collection.

## Overview

Blocks in the Philadelphia Parking Authority's residential permit parking districts. The OpenDataPhilly record gives no other description.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/residential_parking_permit_blocks/residential_parking_permit_blocks.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one block face in a residential permit parking district. `district_number` is the permit district. `latitude` and `longitude` repeat the point.

- `street` — such as `PINE ST`, `S 13TH ST` or `LOMBARD ST`.
- `latitude` — from `39.8899` to `40.0856`.
- `longitude` — from `-75.2634` to `-75.0709`.
- `district_number` — from `1` to `34`.
- `block` — such as `300`, `400` or `700`.
- `side` — such as `B/S`, `S/S` or `W/S`.
- `city`, `state` — each holds one value on every row, so they carry no information.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `side`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "side", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/residential_parking_permit_blocks/residential_parking_permit_blocks.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/residential_parking_permit_blocks/residential_parking_permit_blocks.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`residential_parking_permit_blocks.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/residential-parking-permit-blocks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
