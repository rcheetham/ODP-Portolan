# AGENTS.md — Complaints Against Police

Guidance for AI agents and LLMs working with this collection.

## Overview

PPD describes the four Complaints Against Police datasets: "The Complaints Against Police (CAP) dataset documents the civilian complaints alleging police misconduct; the CAP Findings dataset provides demographic details of the police officer involved, the allegations, and the status of the PPD's Internal Affairs Division's investigation of and findings (if available) about the allegation; the Complainant Demographics dataset shows the race, sex, and age of each person who filed a complaint against a police officer by complaint number, and CAP History dataset details the timeline by which PPD released the complaint, concluded the investigation, and determined any resulting discipline." The source "Includes data from the past five years", so older complaints leave the source. The versions of this collection keep them.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_complaints/ppd_complaints.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `complaint_id` — the complaint, unique per row, such as `21-0001`. On all but one row, the first two digits are the year PPD received the complaint. The other three complaint tables join on it.
- `date_received` — when PPD received the complaint.
- `incident_date_extract`, `incident_time_extract` — when the incident happened, extracted from the summary. Some are null, and a few are later than `date_received`.
- `district_occurrence` — the police district, as four digits such as `0900`.
- `general_cap_classification` — the allegation type in upper case, such as `LACK OF SERVICE`.
- `summary` — the complaint narrative, written by PPD.
- `the_geom`, `the_geom_webmercator` — empty text columns that the Carto table carries. The table has no geometry.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

The source keeps five years of complaints. The versions of this collection keep the complaints that leave it.

`ppd_complaints_history` has a row for almost every complaint. A few recent complaints have no row there yet.

## Example queries

Complaints per year by type:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(date_received) AS year, general_cap_classification, count(*) AS complaints
FROM read_parquet(getvariable('base') || '/public_safety/ppd_complaints/ppd_complaints.parquet')
GROUP BY ALL ORDER BY 1, 3 DESC;
```

## Versions

`ppd_complaints.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is monthly ([source](https://opendataphilly.org/datasets/complaints-against-police/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
