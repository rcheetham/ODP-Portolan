# AGENTS.md — OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises

Guidance for AI agents and LLMs working with this collection.

## Overview

A database of all Minority/Women/Disable Owned (MWD) owned businesses that are registered with the City of Philadelphia's Office of Economic Opportunity (OEO).

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/oeo_registry/oeo_registry.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one business certified by the Office of Economic Opportunity. `certification_type` holds codes such as `MBE` (minority-owned), `WBE` (women-owned) and `MWBE` (both).

- `company_name` — such as `CSA CENTRAL, INC.` or `Chris Baldwin Bell`.
- `dba_name` — such as `N/A` or `SRW`.
- `owner_first` — such as `Karen`, `Patricia` or `Barbara`.
- `owner_last` — such as `Jones`, `Williams` or `Smith`.
- `physical_address` — such as `985 Old Eagle School Road, Suite 509` or `107 Angelica Street`.
- `physical_address_city` — such as `Philadelphia`, `New York` or `PHILADELPHIA`.
- `physical_address_state` — such as `PA`, `NJ` or `MD`. `PA` is most rows.
- `physical_address_zip` — from `1519` to `98684`. Null on some rows.
- `mailing_address` — such as `985 Old Eagle School Road, Suite 509` or `107 Angelica Street`.
- `mailing_address_city` — such as `Philadelphia`, `New York` or `PHILADELPHIA`.
- `mailing_address_state` — such as `PA`, `NJ` or `MD`. `PA` is most rows.
- `mailing_address_zip` — from `1519` to `98665`. Null on some rows.
- `phone` — such as `215-564-1400` or `267-838-9873`.
- `fax` — such as `000-000-0000` or `999-999-9999`.
- `email` — such as `attorneyjw@yahoo.com` or `info@cameron8llc.com`.
- `agency` — such as `Philadelphia`. `Philadelphia` is most rows.
- `certification_type` — such as `MBE`, `WBE` or `MWBE`.
- `capability` — such as `Construction` or `20210	JANITORIAL SVC-GENERAL;`.
- `date_added` — one of `01/05/2017 04:00:36 AM`, `01/05/2017 04:00:35 AM` or `01/05/2017 04:00:34 AM`. `01/05/2017 04:00:36 AM` is most rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

The ZIP code columns are integers, so ZIP codes that start with `0` lost the zero. `fax` holds placeholders such as `000-000-0000`.

## Example queries

Rows per `certification_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "certification_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/oeo_registry/oeo_registry.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`oeo_registry.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/oeo-registry-of-certified-minoritywomendisable-owned-business-enterprises/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
