# AGENTS.md — Lead Paint Certifications

Guidance for AI agents and LLMs working with this collection.

## Overview

The current lead certification status of each property in the city by OPA account number, from the Lead and Healthy Homes Program. Owners of property built before 1978 must certify it lead free or lead safe before they rent it. A table without geometry.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/lhhp_lead_certifications/lhhp_lead_certifications.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `opa_account` — the Office of Property Assessment account number, 9 digits as a string. A few accounts appear on two rows.
- `retired_opa_flag` — `1` when the OPA account is retired.
- `lhhp_certification_status` — `Certified`, `Not Certified`, `Expired`, `Exempt`, `Pending`, or `Unknown`.
- `lhhp_status_type` — for certified and exempt properties: `Lead-Safe`, `Lead-Free`, `Built after 1978`, `Hotel`.
- `lhhp_cert_date`, `lhhp_cert_expiration_date` — when the certification was issued and when it expires.
- `lhhp_status_details` — a sentence that explains the status. `status_details_type` is its code.
- `li_license_status_desc` — whether the property has an active rental or family daycare license. `li_rl_*` columns describe the rental license, `li_cc_*` the child care license.
- `opa_owner_1`, `opa_owner_2` — owner names from OPA records.
- `opa_year_built` — a string. Some values are `0` or a future year.

## Data quality & usage notes

The table covers every property, not only rentals. Filter `li_license_status_desc = 'Active Rental License'` to look at rentals.

It has no geometry. `opa_account` joins to `opa_id` in the vacancy indicators. It does not join to `dor_parcel`, which uses Department of Records ids.

## Example queries

Certification status of properties with an active rental license:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT lhhp_certification_status, count(*) AS properties
FROM read_parquet(getvariable('base') || '/health_human_services/lhhp_lead_certifications/lhhp_lead_certifications.parquet')
WHERE li_license_status_desc = 'Active Rental License'
GROUP BY 1 ORDER BY 2 DESC;
```

Vacant buildings that hold an active rental license:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT l.opa_account, l.address, l.lhhp_certification_status
FROM read_parquet(getvariable('base') || '/health_human_services/lhhp_lead_certifications/lhhp_lead_certifications.parquet') l
JOIN read_parquet(getvariable('base') || '/property/vacant_indicators_bldg/vacant_indicators_bldg.parquet') v ON v.opa_id = l.opa_account
WHERE l.li_license_status_desc = 'Active Rental License'
LIMIT 10;
```

## Versions

`lhhp_lead_certifications.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/lead-paint-certs/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
