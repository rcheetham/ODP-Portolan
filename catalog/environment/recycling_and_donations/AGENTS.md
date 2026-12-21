# AGENTS.md — Recycling and Donations Resources

Guidance for AI agents and LLMs working with this collection.

## Overview

A dataset of the places to donate or recycle items in Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/recycling_and_donations/recycling_and_donations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one place or service that takes items for recycling or donation. `services_offered` lists what it takes.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `organization_name` — such as `Pep Boys Auto Parts & Service`, `Jiffy Lube` or `ADL Auto Repair Inc`.
- `street_address` — such as `[Online Resource - Pick Up Only]` or `100 N. 2nd St. Philadelphia, PA 19106`. Null on some rows.
- `phone_number` — such as `(215) 832-0815`, `(757) 703-3824` or `(855) 466-7467`. Null on some rows.
- `website` — Null on some rows.
- `services_offered` — such as `['Source-separated recycling']` or `['Used motor oil']`.
- `tags` — Null on some rows.
- `lat` — from `39.8806` to `40.1217`. Null on some rows.
- `lon` — from `-75.245` to `-74.9583`. Null on some rows.
- `hide_on_finder` — null on every row.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/recycling_and_donations/recycling_and_donations.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`recycling_and_donations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/recycling-donations-resources/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
