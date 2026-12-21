# AGENTS.md — Philadelphia Police Complaint Archive: Complainants (July 2018)

Guidance for AI agents and LLMs working with this collection.

## Overview

Late last year, the City of Philadelphia began posting online certain data about civilian complaints against the Philadelphia Police Department. The City will only make these data available on a five-year rolling basis, however.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/police_complaint_complainants_2018_07/police_complaint_complainants_2018_07.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

A copy of the police complaint data the City published in July 2018, kept by the Philly Declaration project. It holds complaints the City no longer publishes. Each `cap_number` is one complaint. Each row is one complainant. Every `cap_number` joins to `police_complaints_2018_07`.

- `cap_number` — such as `13-0121`, `13-0230` or `13-0722`.
- `complainant_sex` — such as `Male`, `Female` or `Unknown`. `Male` is most rows.
- `complainant_race` — such as `Black`, `White` or `Unknown`. `Black` is most rows.
- `complainant_age` — such as `Unknown`, `25` or `27`.
- `complainant_initials` — such as `AB`, `JM` or `MM`.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `complainant_sex`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "complainant_sex", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/police_complaint_complainants_2018_07/police_complaint_complainants_2018_07.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`police_complaint_complainants_2018_07.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
