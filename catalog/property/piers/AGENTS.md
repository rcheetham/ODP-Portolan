# AGENTS.md — Piers

Guidance for AI agents and LLMs working with this collection.

## Overview

This represents waterway structures that may require pier certifications.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/piers/piers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `pier_id` — the pier. It is unique. Some values match `structure_id` in `li_building_cert_summary`.
- `pier_name` — such as `PIER 40` or `Navy Yard - Pier 1`. A few names repeat.
- `address` — the address. Null on some rows, and some start with a space.
- `parcel_id_num`, `parcel_id_source` — the parcel and the agency that gave it: `LI`, `PWD` or `DOR`. `parcel_id_num` is null for every `LI` row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT parcel_id_source, count(*) AS piers
FROM read_parquet(getvariable('base') || '/property/piers/piers.parquet')
GROUP BY 1;
```

## Versions

`piers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/piers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
