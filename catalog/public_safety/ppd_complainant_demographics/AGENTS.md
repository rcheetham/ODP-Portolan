# AGENTS.md — Complaints Against Police: Complainant Demographics

Guidance for AI agents and LLMs working with this collection.

## Overview

PPD describes the four Complaints Against Police datasets: "The Complaints Against Police (CAP) dataset documents the civilian complaints alleging police misconduct; the CAP Findings dataset provides demographic details of the police officer involved, the allegations, and the status of the PPD's Internal Affairs Division's investigation of and findings (if available) about the allegation; the Complainant Demographics dataset shows the race, sex, and age of each person who filed a complaint against a police officer by complaint number, and CAP History dataset details the timeline by which PPD released the complaint, concluded the investigation, and determined any resulting discipline." The source "Includes data from the past five years", so older complaints leave the source. The versions of this collection keep them.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_complainant_demographics/ppd_complainant_demographics.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`ppd_complainant_demographics.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is monthly ([source](https://opendataphilly.org/datasets/complaints-against-police/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
