# AGENTS.md — Licenses and Inspections Building Certifications

Guidance for AI agents and LLMs working with this collection.

## Overview

Certain buildings in the City of Philadelphia require periodic inspections. These inspections are performed by licensed inspection companies. This collection mirrors the `BUILDING_CERTS` service of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/li_building_certs/li_building_certs.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one building certification inspection. The table has no geometry.

- `buildingcertnumber`, `posse_jobid` — the certification. Each is unique.
- `buildingcerttype` — the system, such as `Fire Alarm Certification` or `Sprinkler Certification`.
- `inspectiondate`, `inspectionresult` — the inspection and its result: `Certified`, `Deficient`, `Safe with Repair`, `Safe` or `Unsafe`.
- `expirationdate` — when the certification expires. Null on some rows.
- `bin` — the Building Identification Number. It matches `structure_id` in `li_building_cert_summary`.
- `contractorname`, `contractoraddress` — the contractor that did the inspection.
- `address`, `unit_type`, `unit_num`, `zip`, `council_district` — the location.

## Data quality & usage notes

- `zip` is either five digits or ZIP+4. A few rows hold the placeholder `88888`.
- Some inspection dates are decades old. Filter by `inspectiondate` for current work.

## Example queries

Results by certification type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT buildingcerttype, inspectionresult, count(*) AS inspections
FROM read_parquet(getvariable('base') || '/property/li_building_certs/li_building_certs.parquet')
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

## Versions

`li_building_certs.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-building-certifications/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
