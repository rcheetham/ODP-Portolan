# AGENTS.md — Philadelphia Household Internet Assessment Survey

Guidance for AI agents and LLMs working with this collection.

## Overview

A survey assessment on home broadband and device access in the City of Philadelphia.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/household_internet_survey_2021/household_internet_survey_2021.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`household_internet_survey_2021.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-household-internet-assessment-survey/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
