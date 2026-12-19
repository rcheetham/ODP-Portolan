# AGENTS.md — PA Intermediate Care Facilities

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Intermediate Care Facilities dataset includes facilities where care is provided to acute care patients who are medically stable but too unstable to be treated in alternative healthcare settings such as home, ambulatory, or traditional skilled long term care. When possible, efforts were made to confirm the rooftop location of each intermediate care facility.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_intermediate_care_facilities/pa_intermediate_care_facilities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pa_intermediate_care_facilities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-intermediate-care-facilities/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
