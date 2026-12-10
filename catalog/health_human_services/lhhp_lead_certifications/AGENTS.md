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

## Versions

`lhhp_lead_certifications.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/lead-paint-certs/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
