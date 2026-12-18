# AGENTS.md — Licenses and Inspections District Offices

Guidance for AI agents and LLMs working with this collection.

## Overview

Location and contact information for the L&I district offices. For all L&I data related inquiries contact ligisteam@phila.gov.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_district_offices/li_district_offices.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `INSPECTION_UNIT` — such as `Construction Services`, `Code Enforcement` or `Vending`.
- `DISTRICT` — the district the office serves, such as `SOUTH`. Null on four offices.
- `STREET_ADDRESS`, `UNIT`, `ZIP_CODE` — the office address. Some buildings hold more than one office.
- `PHONE_NUMBER`, `EMAIL` — contact details.

## Data quality & usage notes

Some `EMAIL` values end with a carriage return and a line feed. Trim them before use. The column names are in capitals.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT INSPECTION_UNIT, DISTRICT, STREET_ADDRESS, trim(EMAIL, E'\r\n ') AS email
FROM read_parquet(getvariable('base') || '/economy/li_district_offices/li_district_offices.parquet')
ORDER BY 1, 2;
```

## Versions

`li_district_offices.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-district-offices/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
