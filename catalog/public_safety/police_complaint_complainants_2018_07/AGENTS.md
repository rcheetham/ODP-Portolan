# AGENTS.md — Philadelphia Police Complaint Archive: Complainants (July 2018)

Guidance for AI agents and LLMs working with this collection.

## Overview

Late last year, the City of Philadelphia began posting online certain data about civilian complaints against the Philadelphia Police Department. The City will only make these data available on a five-year rolling basis, however.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/police_complaint_complainants_2018_07/police_complaint_complainants_2018_07.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`police_complaint_complainants_2018_07.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
