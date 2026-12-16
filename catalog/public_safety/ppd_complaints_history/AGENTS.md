# AGENTS.md — Complaints Against Police: History

Guidance for AI agents and LLMs working with this collection.

## Overview

PPD describes the four Complaints Against Police datasets: "The Complaints Against Police (CAP) dataset documents the civilian complaints alleging police misconduct; the CAP Findings dataset provides demographic details of the police officer involved, the allegations, and the status of the PPD's Internal Affairs Division's investigation of and findings (if available) about the allegation; the Complainant Demographics dataset shows the race, sex, and age of each person who filed a complaint against a police officer by complaint number, and CAP History dataset details the timeline by which PPD released the complaint, concluded the investigation, and determined any resulting discipline." The source "Includes data from the past five years", so older complaints leave the source. The versions of this collection keep them.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_complaints_history/ppd_complaints_history.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `complaint_id` — the complaint, unique per row. Every value matches `ppd_complaints`.
- `uploaded`, `investigation_complete`, `discipline_complete` — the month of each step, as text such as `2025-09`. `UNKNOWN` when PPD does not know it. Null on some rows.
- `the_geom`, `the_geom_webmercator` — empty text columns that the Carto table carries. The table has no geometry.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

Filter out `UNKNOWN` before you compare months. A month sorts correctly as text.

## Example queries

Months from upload to completed investigation:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT complaint_id,
  date_diff('month', strptime(uploaded, '%Y-%m'), strptime(investigation_complete, '%Y-%m')) AS months
FROM read_parquet(getvariable('base') || '/public_safety/ppd_complaints_history/ppd_complaints_history.parquet')
WHERE uploaded <> 'UNKNOWN' AND investigation_complete <> 'UNKNOWN'
ORDER BY 2 DESC LIMIT 10;
```

## Versions

`ppd_complaints_history.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is monthly ([source](https://opendataphilly.org/datasets/complaints-against-police/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
