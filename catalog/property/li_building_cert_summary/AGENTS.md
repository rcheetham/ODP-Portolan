# AGENTS.md — Licenses and Inspections Building Certifications (summary)

Guidance for AI agents and LLMs working with this collection.

## Overview

Certain buildings in the City of Philadelphia require periodic inspections. These inspections are performed by licensed inspection companies. This collection mirrors the `BUILDING_CERT_SUMMARY` service of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/li_building_cert_summary/li_building_cert_summary.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_building_cert_summary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-building-certifications/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
