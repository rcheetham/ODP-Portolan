# AGENTS.md — PA Medical Marijuana Dispensaries

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Medical Marijuana Dispensaries dataset includes facilities where medical marijuana is dispensed. When possible, efforts were made to confirm the rooftop location of each medical marijuana dispensary.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_medical_marijuana_dispensaries/pa_medical_marijuana_dispensaries.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pa_medical_marijuana_dispensaries.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-medical-marijuana-dispensaries/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
