# AGENTS.md — Narcan Administrations By ZIP Code

Guidance for AI agents and LLMs working with this collection.

## Overview

Percent change of Narcan administrations in each zip code by year.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/narcan_administrations_zip/narcan_administrations_zip.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The table has no geometry. One row is one ZIP Code.

- `zip_code` — the ZIP Code. One row holds `Totals`, the citywide row.
- `pct_chng_21_22`, `pct_chng_22_23`, `pct_chng_23_24` — the percent change in Narcan administrations from one year to the next.
- `pct_chng_24_25` to `pct_chng_28_29` — null on every row.

## Data quality & usage notes

- The table holds no counts, so the changes cannot be added across ZIP Codes.
- Exclude the `Totals` row before you rank ZIP Codes.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT zip_code, pct_chng_23_24
FROM read_parquet(getvariable('base') || '/health_human_services/narcan_administrations_zip/narcan_administrations_zip.parquet')
WHERE zip_code <> 'Totals'
ORDER BY pct_chng_23_24 DESC LIMIT 5;
```

## Versions

`narcan_administrations_zip.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/narcan-administrations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
