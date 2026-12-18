# AGENTS.md — Street Name Alias List

Guidance for AI agents and LLMs working with this collection.

## Overview

Table to display street names which have aliased street names associated with them.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_name_aliases/street_name_aliases.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one other name for a street segment. The table has no geometry.

- `SEG_ID` — the street segment, as a decimal number. Almost all match `seg_id` in `street_centerline`. A segment can have several aliases.
- `PRE_DIR`, `NAME`, `TYPE` — the alias, such as `ROUTE 1` or `I 76`.
- `SUF_DIR` — null on every row.

## Data quality & usage notes

Cast `SEG_ID` to an integer before a join.

## Example queries

All names for Roosevelt Boulevard segments:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTINCT a.NAME
FROM read_parquet(getvariable('base') || '/transportation/street_name_aliases/street_name_aliases.parquet') a
JOIN read_parquet(getvariable('base') || '/transportation/arterial_streets/arterial_streets.parquet') s
  ON s.seg_id = a.SEG_ID::int
WHERE s.st_name = 'ROOSEVELT';
```

## Versions

`street_name_aliases.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-name-alias-list/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
