# AGENTS.md — OPA Properties

Guidance for AI agents and LLMs working with this collection.

## Overview

Property characteristics and assessments "from the Office of Property Assessment for all properties in Philadelphia". OPA notes that some values "may not yet reflect the data used to calculate the most recent tax year's property value."

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/opa_properties_public/opa_properties_public.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`opa_properties_public.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/philadelphia-properties-and-assessment-history/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
