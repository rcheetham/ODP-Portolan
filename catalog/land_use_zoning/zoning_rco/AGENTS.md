# AGENTS.md — Registered Community Organizations (RCO) Boundaries

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of Registered Community Organizations (RCO) as established under the City of Philadelphia Zoning Code enacted December 15, 2011 and made effective August 22, 2012.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/zoning_rco/zoning_rco.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one Registered Community Organization.

- `organization_name` — the RCO. It is unique.
- `lni_id` — the L&I identifier. It is unique.
- `org_type` — `Other`, `Ward`, `SSD` or `NID`. Null on some rows.
- `organization_address`, `meeting_location_address` — free text with line breaks.
- `primary_name`, `primary_email`, `primary_phone`, `p_phone_ext` — the primary contact.
- `alternate_name`, `alternate_email`, `alternate_phone`, `a_phone_ext`, `alternate_address` — the alternate contact.
- `preffered_contact_method` — `Email` or `Mail`. The column name is misspelled in the source.
- `expirationyear` — the year the registration ends.
- `effective_date` — when the registration started. Null on some rows.
- `websites` — free text.

## Data quality & usage notes

- RCO polygons overlap. A parcel can be inside more than one RCO.
- Text fields hold line breaks, tabs and leading spaces. Trim them before you compare.
- One `alternate_address` holds an email address.

## Example queries

The RCOs that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT organization_name, org_type, primary_email
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_rco/zoning_rco.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`zoning_rco.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/registered-community-organizations-rco-boundaries/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
