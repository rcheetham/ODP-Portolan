# AGENTS.md — Zip Codes

Guidance for AI agents and LLMs working with this collection.

## Overview

The purpose of this dataset is to represent the Zip Code areas for the City of Philadelphia. The edges of Zip Codes are slightly modified for logical and cartographic purposes. This collection mirrors the `Zipcodes_Poly` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/zip_codes/zip_codes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `code` — the ZIP Code as five-character text, such as `19102`. It is unique.
- `cod` — a short number for each ZIP Code. It is unique.

## Data quality & usage notes

The City states that the edges are slightly modified for logical and cartographic purposes, so they do not match USPS delivery areas exactly. Keep `code` as text when you join to a ZIP Code column in another collection.

## Example queries

NAC offices per ZIP Code:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT z.code, count(n.*) AS nac_offices
FROM read_parquet(getvariable('base') || '/boundaries/zip_codes/zip_codes.parquet') z
LEFT JOIN read_parquet(getvariable('base') || '/health_human_services/nac_offices/nac_offices.parquet') n
  ON ST_Contains(z.geometry, n.geometry)
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`zip_codes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/zip-codes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
