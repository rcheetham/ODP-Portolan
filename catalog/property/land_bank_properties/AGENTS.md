# AGENTS.md — Philadelphia Land Bank Properties

Guidance for AI agents and LLMs working with this collection.

## Overview

Projects and properties that the Philadelphia Land Bank has been asked to sell or transfer, followed from the Board agenda to the closing. Build Philly Now compiles the data from Land Bank Board agendas, meeting packages and minutes, City Council resolutions, recorded deeds and Land Bank settlement records, and updates it when new meeting records arrive, usually monthly.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/land_bank_properties/land_bank_properties.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`land_bank_properties.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
