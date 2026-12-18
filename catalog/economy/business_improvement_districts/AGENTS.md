# AGENTS.md — Business Improvement Districts (BID)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set provides geographic boundaries and basic information for Philadelphia’s 15 Business Improvement Districts (BID) as well the University City District and Sports Complex District. More information available here This data set may be helpful to property owners, property purchasers or title companies seeking to know if a property exists within a BID.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/business_improvement_districts/business_improvement_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `organization` — the district name in capitals. It is unique.
- `contact`, `collections`, `phone`, `website` — contact details for the district office.
- `bill_number` — the City Council bill that created or renewed the district. Null on two rows.
- `ordination` — a link to that bill on `phila.legistar.com`. Null on the same two rows.
- `expiration_date` — when the district's authorization ends. Null on the same two rows.
- `notes` — free text, on four rows. Two say that the district is funded through voluntary contributions.
- `update_date` — when the City last edited the row.

## Data quality & usage notes

Some values carry a leading space, such as the `contact` value ` info@northbroad.org`. Trim text before you compare it.

## Example queries

Districts whose authorization ends first:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT organization, expiration_date
FROM read_parquet(getvariable('base') || '/economy/business_improvement_districts/business_improvement_districts.parquet')
WHERE expiration_date IS NOT NULL
ORDER BY expiration_date LIMIT 5;
```

## Versions

`business_improvement_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/business-improvement-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
