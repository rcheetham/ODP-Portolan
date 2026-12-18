# AGENTS.md — Vending Regulations

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset shows areas where vending activity is regulated by Chapter 9 of the Philadelphia Code: Street Vendors, Sidewalk Vendors in Center City, Sidewalk Sales, and Sidewalk Vendors in Neighborhood Business Districts. These regulations include information regarding the locations of vending prohibitions, exceptions to vending prohibitions, and neighborhood business districts (AKA special vending districts).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/vending_regulations/vending_regulations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `code_ref` — the code section, such as `§ 9-203.(7)(o)(.1)`. A few sections have more than one polygon.
- `code_ref_link` — a link to the section in the code library.
- `code_topic` — `Sidewalk Sales`, `Street Vendors`, or one of two `Sidewalk Vendors` topics.
- `regulation_type` — `Prohibition`, `Exception` or `Business District`.
- `unmapped_exceptions` — `Refer to the code library for details.` when the section has exceptions that the map does not show. Otherwise the text `None`.
- `effective_date` — the same date on every row.
- `created_user`, `created_date`, `edit_user`, `edit_date` — editing metadata.
- `bill_link`, `archive_date` — null on every row.

## Data quality & usage notes

- `unmapped_exceptions` holds the text `None`, not a null. Compare it as text.
- Read the code section when `unmapped_exceptions` is not `None`. The polygon alone overstates the prohibition.

## Example queries

Regulations by topic and type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT code_topic, regulation_type, count(*) AS polygons
FROM read_parquet(getvariable('base') || '/economy/vending_regulations/vending_regulations.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`vending_regulations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vending-regulations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
