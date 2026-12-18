# AGENTS.md — OCF Assets Kensington

Guidance for AI agents and LLMs working with this collection.

## Overview

Office of Children and Families (OCF) assets are “brick-and-mortar” locations that offer OCF-funded services and resources. This includes Out-of-School Time, Truancy Intervention and Prevention Services, PHLpreK, and free meal sites as well as Juvenile Justice programs and Child Welfare Diversion services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/ocf_assets_kensington/ocf_assets_kensington.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`ocf_assets_kensington.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ocf-assets-kensington/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
