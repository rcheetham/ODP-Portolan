# AGENTS.md — City Landmarks (aliases)

Guidance for AI agents and LLMs working with this collection.

## Overview

Other names for the City landmarks, such as vanity names. A table without geometry.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/landmark_alias/landmark_alias.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `ALIAS` — another name for a landmark.
- `ALIAS_TYPE` — `Colloquial`, `Vanity`, `Secondary`, or `Historic`.
- `SOURCE` — where the alias came from. Often null.
- `FOREIGN_KEY` — a GUID meant to point at a landmark.

## Data quality & usage notes

`FOREIGN_KEY` matches no `GLOBALID` in the published `landmark_points` or `landmark_poly`. The join returns zero rows, so this table cannot be linked to a landmark from the published data.

## Example queries

Aliases by type:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ALIAS_TYPE, count(*) AS aliases
FROM read_parquet(getvariable('base') || '/arts_culture_history/landmark_alias/landmark_alias.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`landmark_alias.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/city-landmarks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
