# AGENTS.md — Philadelphia Police Complaint Archive: Findings (July 2018)

Guidance for AI agents and LLMs working with this collection.

## Overview

Late last year, the City of Philadelphia began posting online certain data about civilian complaints against the Philadelphia Police Department. The City will only make these data available on a five-year rolling basis, however.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/police_complaint_findings_2018_07/police_complaint_findings_2018_07.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A copy of the police complaint data the City published in July 2018, kept by the Philly Declaration project. It holds complaints the City no longer publishes. Each `cap_number` is one complaint. Each row is one allegation against one officer. Every `cap_number` joins to `police_complaints_2018_07`.

- `cap_number` — such as `14-0258`, `17-0401` or `13-0107`.
- `po_initials` — such as `UNK`, `JM` or `JS`.
- `po_race` — such as `White`, `Black` or `Latino`. `White` is most rows.
- `po_sex` — one of `Male`, `Female` or `UNK`. `Male` is most rows.
- `allegations_investigated` — such as `Departmental Violation`, `Lack of Service` or `Physical Abuse`.
- `investigative_findings` — one of `Other than Sustained Finding`, `Sustained Finding` or `Pending`. `Other than Sustained Finding` is most rows.
- `disciplinary_findings` — such as `Not Applicable`, `Training/Counseling` or `Pending`. `Not Applicable` is most rows.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `po_race`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "po_race", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/police_complaint_findings_2018_07/police_complaint_findings_2018_07.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`police_complaint_findings_2018_07.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
