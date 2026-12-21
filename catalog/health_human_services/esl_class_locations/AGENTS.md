# AGENTS.md — Philadelphia ESL (English as a Second Language) Class Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Location of English as a Second Language (ESL) classes in Philadelphia. To find the best site to visit for ESL classes, or to enroll in training for volunteers to become an ESL tutor, please contact the Office of Adult Education at 215-686-5250.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/esl_class_locations/esl_class_locations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`esl_class_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-esl-english-as-a-second-language-class-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
