# AGENTS.md — Police Service Areas

Guidance for AI agents and LLMs working with this collection.

## Overview

There are currently 65 Police Service Areas (PSA) boundaries in Philadelphia with two to four per District. These boundaries replaced a much smaller boundary, Sectors in 2009.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/police_service_areas/police_service_areas.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `psa_num` — the PSA code as text, such as `011` or `77A`. It is unique. Its first two characters are always the district, `dist_numc`.
- `dist_numc` — the police district as two-character text, such as `01` or `77`.
- `div_code` — the police division, such as `CPD`, `NEPD`, `SWPD`.
- `sect_code` — null on all rows but one.

## Data quality & usage notes

Keep `psa_num` and `dist_numc` as text. A cast to a number drops the leading zero and fails on `77A`.

## Example queries

Service areas per division:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT div_code, count(*) AS psas
FROM read_parquet(getvariable('base') || '/boundaries/police_service_areas/police_service_areas.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`police_service_areas.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/police-service-areas/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
