# AGENTS.md — PA Municipal Waste Operations

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes point-locations and names of Municipal Waste Operations, or a PA Department of Environmental Protection primary facility type related to the Waste Management Municipal Waste Program. Related subtypes included are composting facilities, abandoned landfills, active landfills, and transfer stations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_municipal_waste_operations/pa_municipal_waste_operations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pa_municipal_waste_operations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dep-municipal-waste-operations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
