# AGENTS.md — City-Registered Local Businesses

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia gives preference to certified local businesses through its Local Business Entity program. This dataset provides a list of currently certified local businesses registered with the City of Philadelphia.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/registered_local_businesses/registered_local_businesses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one business certified as a Local Business Entity by the City. `approval_date` is the date of certification.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `business_name` — unique on every row, such as `12th Street Cantina Inc`.
- `business_address` — such as `1119 PINE STREET SUITE 101`, `1918 PEMBERTON STREET` or `2400 GERMANTOWN AVE`.
- `city` — such as `PHILADELPHIA`, `Philadelphia` or `BENSALEM`. `PHILADELPHIA` is most rows.
- `state` — such as `PA`, `Pa` or `NJ`. `PA` is most rows.
- `zip_code` — such as `19103`, `19106` or `19102`.
- `business_contact` — such as `Jerry Dowling`, `ANTONIO CERQUEIRA` or `BRITAINY STEPHENS`.
- `email` — such as `GDOWLING@CHAPMANAUTOGROUP.COM`, `JCIERVO@CRESCENTIRON.COM` or `RAYBYRAY@AOL.COM`.
- `website` — unique on every row, such as `OLIVIERIANDASSOC.COM`. Null on most rows.
- `approval_date` — from 2024 to 2026.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `state`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "state", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/registered_local_businesses/registered_local_businesses.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`registered_local_businesses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-registered-local-businesses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
