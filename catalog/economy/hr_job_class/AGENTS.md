# AGENTS.md — Civil Service Positions Details (Job Classes)

Guidance for AI agents and LLMs working with this collection.

## Overview

These datasets show job classification and pay ranges details about Civil Service positions approved by the Civil Service commission and Administrative board. This collection mirrors the `hr_job_class` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hr_job_class/hr_job_class.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`hr_job_class.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/civil-service-positions-details/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
