# AGENTS.md — Homes Saved

Guidance for AI agents and LLMs working with this collection.

## Overview

To prevent homeowners from becoming homeless due to foreclosure, the City initiated the Residential Mortgage Foreclosure Prevention Program, an innovative program that links a Court of Common Pleas order requiring that homeowners facing foreclosure have an opportunity to meet with their lenders to negotiate an alternative to foreclosure with City-funded housing counseling, outreach, a hotline and legal assistance. Working together, the City and the Court have created and implemented a national model.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/homes_saved/homes_saved.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row counts the properties that the Residential Mortgage Foreclosure Prevention Program saved in one census tract. `census_tract` is the tract number, not a GEOID.

- `census_tract` — from `0` to `982`. Null on some rows.
- `number_of_properties` — from `1` to `317`.
- `date_added` — in 2016 on every row.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

`census_tract` is `0` on some rows. Treat it as unknown.

## Example queries

## Versions

`homes_saved.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/homes-saved/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
