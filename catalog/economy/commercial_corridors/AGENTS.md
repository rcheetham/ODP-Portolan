# AGENTS.md — Commercial Corridors of Philadelphia

Guidance for AI agents and LLMs working with this collection.

## Overview

These are commercial corridors, centers, districts, and projects that provide consumer-oriented goods and services, including retail, food and beverage, and personal, professional, and business services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/commercial_corridors/commercial_corridors.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `pcpc_num` — the Planning Commission corridor number. It is unique.
- `name` — the corridor name, such as `54th and Woodland`. Some names start with `reserved -`.
- `p_dist` — the planning district.
- `survey_year` — the year of the corridor's field survey, from 2011 to 2017.
- `gla`, `gla_2003`, `gla_1995` — gross leasable area in square feet, stored as text with thousands separators, such as `45,000`.
- `comm_count`, `occ_count`, `vac_count` — commercial, occupied and vacant storefronts. `_2003` and `_1995` columns hold earlier surveys.
- `vac_rate`, `vac_rate_2003`, `vac_rate_1995` — vacancy as text that ends with a percent sign.
- `corridor_type`, `phys_char`, `stage`, `cond_pub`, `cond_priv`, `store_mix`, `cond_sum` — integer survey scores.
- `crm_org`, `ss_dist`, `cdc_tax_credit`, `e_zones` — the corridor manager, special services district, CDC tax credit holder and empowerment zone, where any applies.
- `fy12_mgmt` to `fy16_19_pd` — City programs and dollar amounts by fiscal year: corridor management, cleaning, storefront improvement (`sip`), InStore (`is`), business plans (`sbp`) and projects (`pd`). Most rows are null.

## Data quality & usage notes

- Remove the commas from `gla` before a cast to a number.
- One `vac_rate` value is the spreadsheet error `#VALUE!`. Use `TRY_CAST` after you remove the percent sign, or compute the rate from `vac_count / comm_count`.
- `cond_sum_1995` is text, and one value is `s`.
- `crm_org` spells `Office of Business Services` two ways, one with a double space.

## Example queries

Corridors with the most vacant storefronts in their latest survey:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT name, p_dist, survey_year, vac_count, comm_count,
       round(vac_count / comm_count, 3) AS vacancy
FROM read_parquet(getvariable('base') || '/economy/commercial_corridors/commercial_corridors.parquet')
WHERE comm_count > 0
ORDER BY vac_count DESC LIMIT 5;
```

## Versions

`commercial_corridors.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/commercial-corridors-of-philadelphia/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
