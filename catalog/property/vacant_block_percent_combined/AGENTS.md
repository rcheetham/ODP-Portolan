# AGENTS.md — Vacant Property Indicators Percentage by Block (combined)

Guidance for AI agents and LLMs working with this collection.

## Overview

Block by block percentages across Philadelphia showing the percentages of properties (buildings and lots) in each block considered likely to be vacant by the city's Vacant Property Indicators Model. This collection mirrors the `Vacant_Block_Percent_Combined` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/vacant_block_percent_combined/vacant_block_percent_combined.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one city block.

- `parcelcount` — the parcels on the block.
- `combinedvaccount` — the parcels with vacant land or a vacant building.
- `combinedvacpercentage` — `combinedvaccount` as a percent of `parcelcount`, from 0 to 100.
- `date_update` — the same date on every row.

## Data quality & usage notes

A small number of rows have no geometry and null counts. The blocks are the same as in `vacant_block_percent_building`.

## Example queries

Blocks where every parcel is vacant:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS blocks
FROM read_parquet(getvariable('base') || '/property/vacant_block_percent_combined/vacant_block_percent_combined.parquet')
WHERE combinedvacpercentage = 100;
```

## Versions

`vacant_block_percent_combined.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vacant-property-indicators-percentage-by-block/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
