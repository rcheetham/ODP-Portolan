# AGENTS.md — ARCHIVED: Valet Parking Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Data is from 2015 and does not currently receive any updates.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/valet_parking_locations/valet_parking_locations.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one valet parking zone in 2015. `spaces` is the number of spaces. The source table has no geometry, so this mirror has none.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `parking_district` — such as `6th District`, `9th District` or `South Philadelphia`.
- `zone_number` — from `100168` to `102013`.
- `facility` — such as `Penn Hospital`, `Hotel Monaco` or `Hotel Palomar`.
- `location` — such as `210 W. Washington Sq.`, `600 N. Broad St.` or `1 East Penn Sq.`.
- `hours_of_operation` — such as `24/7 Mon-Sun` or `5 pm - 2 am Mon-Sun`.
- `spaces` — such as `2`, `3` or `1`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `parking_district`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "parking_district", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/valet_parking_locations/valet_parking_locations.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`valet_parking_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/archived-valet-parking-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
