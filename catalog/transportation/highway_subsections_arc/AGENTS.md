# AGENTS.md — Highway Subsections (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

The subsection layer was developed to aid the Highway Division in the planning, organizing, and maintaining of the streets within each of the fifty-six sections. Examples include: paving, snow removal, concrete maintenance, and the monitoring/repairing of ditches and potholes. This collection mirrors the `Highway_Subsections_arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/highway_subsections_arc/highway_subsections_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`highway_subsections_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/highway-subsections/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
