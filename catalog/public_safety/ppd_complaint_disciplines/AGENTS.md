# AGENTS.md — Complaints Against Police: Findings

Guidance for AI agents and LLMs working with this collection.

## Overview

PPD describes the four Complaints Against Police datasets: "The Complaints Against Police (CAP) dataset documents the civilian complaints alleging police misconduct; the CAP Findings dataset provides demographic details of the police officer involved, the allegations, and the status of the PPD's Internal Affairs Division's investigation of and findings (if available) about the allegation; the Complainant Demographics dataset shows the race, sex, and age of each person who filed a complaint against a police officer by complaint number, and CAP History dataset details the timeline by which PPD released the complaint, concluded the investigation, and determined any resulting discipline." The source "Includes data from the past five years", so older complaints leave the source. The versions of this collection keep them.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_complaint_disciplines/ppd_complaint_disciplines.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `complaint_id` — the complaint. Every value matches `ppd_complaints`. One complaint has a row for each officer and allegation.
- `officer_id` — a PPD identifier for the officer. Null on some rows, together with the officer's race, sex and unit.
- `po_race`, `po_sex`, `po_assigned_unit` — the officer's race, sex and unit.
- `allegations_investigated` — the allegation, in mixed case, such as `Departmental Violation`.
- `investigative_findings` — `Sustained Finding`, `No Sustained Findings`, `Pending` or `Not Applicable`.
- `disciplinary_findings` — `Guilty Finding`, `No Guilty Findings`, `Training/Counseling`, `Pending` or `Not Applicable`.
- `the_geom`, `the_geom_webmercator` — empty text columns that the Carto table carries. The table has no geometry.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

The allegation names differ from `general_cap_classification` in `ppd_complaints`. Do not join on them.

## Example queries

Findings by allegation:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT allegations_investigated, investigative_findings, count(*) AS allegations
FROM read_parquet(getvariable('base') || '/public_safety/ppd_complaint_disciplines/ppd_complaint_disciplines.parquet')
GROUP BY ALL ORDER BY 1, 3 DESC;
```

Sustained findings by complaint type:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT c.general_cap_classification, count(*) AS sustained
FROM read_parquet(getvariable('base') || '/public_safety/ppd_complaint_disciplines/ppd_complaint_disciplines.parquet') d
JOIN read_parquet(getvariable('base') || '/public_safety/ppd_complaints/ppd_complaints.parquet') c USING (complaint_id)
WHERE d.investigative_findings = 'Sustained Finding'
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`ppd_complaint_disciplines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is monthly ([source](https://opendataphilly.org/datasets/complaints-against-police/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
