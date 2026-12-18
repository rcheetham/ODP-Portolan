# AGENTS.md — Licenses and Inspections Building Certifications (summary)

Guidance for AI agents and LLMs working with this collection.

## Overview

Certain buildings in the City of Philadelphia require periodic inspections. These inspections are performed by licensed inspection companies. This collection mirrors the `BUILDING_CERT_SUMMARY` service of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/li_building_cert_summary/li_building_cert_summary.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one structure and the status of each of its building certifications. The table has no geometry.

- `structure_id` — the Building Identification Number. It is unique, and it matches `bin` in `li_building_certs` on every row.
- `id_type` — `BIN` on every row.
- `*_status` — the certification status for one system, such as `fire_alarm_status` or `sprinkler_status`. Values are `Active`, `Expired`, `Deficient` or `Unsafe`. Null when the structure does not have the system.
- `*_casefile` — the open case for that system, such as `CF-2026-033157`. Mostly null.
- `pier_status`, `pier_casefile`, `private_bridge_casefile` — null on every row.

## Data quality & usage notes

The `structure_id` of a pier matches `pier_id` in `piers` for some piers.

## Example queries

Structures with an expired fire alarm certification and their latest inspection:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT s.structure_id, max(c.inspectiondate) AS last_inspection, any_value(c.address) AS address
FROM read_parquet(getvariable('base') || '/property/li_building_cert_summary/li_building_cert_summary.parquet') s
JOIN read_parquet(getvariable('base') || '/property/li_building_certs/li_building_certs.parquet') c
  ON c.bin = s.structure_id AND c.buildingcerttype = 'Fire Alarm Certification'
WHERE s.fire_alarm_status = 'Expired'
GROUP BY 1 ORDER BY 2 LIMIT 5;
```

## Versions

`li_building_cert_summary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-building-certifications/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
