# AGENTS.md — Licenses and Inspections BEE Case Investigations

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains details and locations related to investigations conducted by the Business Education and Enforcement (BEE) Program, a program run by the Department of Licenses and Inspections Quality of Life and the Commerce Department. The program educates businesses on the law, ensures the businesses have the proper licenses and permits, and tells the businesses to fix any issues that are not meeting the standards required in Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_bee_investigations/li_bee_investigations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `casenumber` — the case, such as `CF-2025-016805`. It is unique. `jobid` is unique too.
- `casefilecreateddate` — when the case opened.
- `casefilestatus` — such as `Closed`, `In Violation` or `In Violation - Court`.
- `caseresponsibility`, `casesource` — the investigator type, such as `Business Compliance Investigator`.
- `casepriority` — mostly `Standard`.
- `programmedinspection`, `programmedinspectionnumber` — the corridor sweep the case came from, such as `Ridge Ave Business Corridor Enforcement`. Null for most cases.
- `mostrecentinv_createddate`, `mostrecentinv_datecompleted`, `mostrecentinv_outcome` — the latest investigation and its result, such as `No Violation Found` or `Case Complied`.
- `address`, `unit_type`, `unit_num`, `zip` — the location. `zip` is ZIP+4 text such as `19145-3905`.
- `geocode_x`, `geocode_y` — the location in the City's projected coordinates. Use `geometry` instead.
- `oid` — a single space on every row.

## Data quality & usage notes

- A small share of rows has no geometry. All but one of them also has no address.
- Use `left(zip, 5)` for the five-digit ZIP Code.

## Example queries

Case outcomes for each corridor sweep:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT programmedinspection, mostrecentinv_outcome, count(*) AS cases
FROM read_parquet(getvariable('base') || '/economy/li_bee_investigations/li_bee_investigations.parquet')
WHERE programmedinspection IS NOT NULL
GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 10;
```

## Versions

`li_bee_investigations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-bee-investigations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
