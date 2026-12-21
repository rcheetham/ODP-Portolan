# AGENTS.md — Philadelphia Police Complaint Archive: Complaints (July 2018)

Guidance for AI agents and LLMs working with this collection.

## Overview

Late last year, the City of Philadelphia began posting online certain data about civilian complaints against the Philadelphia Police Department. The City will only make these data available on a five-year rolling basis, however.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/police_complaints_2018_07/police_complaints_2018_07.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A copy of the police complaint data the City published in July 2018, kept by the Philly Declaration project. It holds complaints the City no longer publishes. Each `cap_number` is one complaint. Each row is one complaint.

- `cap_number` — unique on every row, such as `13-0001`.
- `date_received` — from 2013 to 2018.
- `dist_occurrence` — such as `15`, `19` or `25`.
- `general_cap_classification` — such as `DEPARTMENTAL VIOLATIONS`, `LACK OF SERVICE` or `PHYSICAL ABUSE`.
- `summary` — 

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `general_cap_classification`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "general_cap_classification", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/police_complaints_2018_07/police_complaints_2018_07.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`police_complaints_2018_07.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
