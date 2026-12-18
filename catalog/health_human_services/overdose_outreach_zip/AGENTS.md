# AGENTS.md — Overdose deaths and outreach by ZIP code

Guidance for AI agents and LLMs working with this collection.

## Overview

Overdose deaths and Opioid Response Unit canvasing by ZIP code. ZIP codes with 0 overdose deaths represent a value of less than 10 but are suppressed for privacy reasons.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/overdose_outreach_zip/overdose_outreach_zip.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one ZIP Code in one year.

- `zipcode` — the ZIP Code. Each appears once per year.
- `calendar_year` — the outreach year.
- `sum_engagement`, `sum_fts`, `sum_narcan`, `total_count` — Opioid Response Unit outreach counts in the year.
- `overdose_deaths`, `overdose_year` — set only on the rows of one calendar year, and `overdose_year` is `2024` there. Null on the other rows.

## Data quality & usage notes

The description says that `0` overdose deaths means fewer than 10 deaths, suppressed for privacy. Do not read `0` as zero.

## Example queries

Outreach by year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT calendar_year, sum(sum_engagement) AS engagements, sum(sum_narcan) AS narcan
FROM read_parquet(getvariable('base') || '/health_human_services/overdose_outreach_zip/overdose_outreach_zip.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`overdose_outreach_zip.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/phillystat360-overdose-deaths-by-zip/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
