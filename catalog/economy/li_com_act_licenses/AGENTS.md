# AGENTS.md — Licenses and Inspections Commercial Activity Licenses

Guidance for AI agents and LLMs working with this collection.

## Overview

Commercial Activity Licenses are required by entities doing business in the City of Philadelphia. Information includes license number, application date, issuance date, applicant information, business entity name and other related information.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_com_act_licenses/li_com_act_licenses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_com_act_licenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-commercial-activity-licenses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
