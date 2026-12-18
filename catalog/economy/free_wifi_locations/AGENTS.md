# AGENTS.md — Free Wi-Fi Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

These dataset, dashboard and app tools identify what city-owned sites have free public Wi-Fi available. Between 2025 and 2026, all of these sites are slated to receive fiber install and Meraki Wi-Fi routers that greatly increase the speed and quality of available Wi-Fi.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/free_wifi_locations/free_wifi_locations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `site_name` — the site, such as a recreation center or a library branch. It is unique.
- `dpp_asset_id` — the City asset number, as text. One value appears twice.
- `street_address`, `zip`, `x`, `y` — the location. `x` and `y` are longitude and latitude.
- `program_type`, `program_type_to_display` — the kind of site, such as `PPR_REC` or `LIBRARY`.
- `to_display_site_dashboard` — `ACTIVE` on all rows but one.
- `public_wifi_available`, `meraki_wifi`, `verizon_inet_fiber` — `Y` or `N`. `verizon_inet_fiber` also has `N/A`.
- `current_internet_speed_mbps` — download and upload as text, such as `1000/1000`.
- `total_computers`, `available_computers_to_display`, `computers_public_access_y_n` — computer access at the site.
- `council_district` — the City Council district.
- `census_tract_id` — the Census tract with the prefix `1400000US`, such as `1400000US42101037300`.
- `*_23` and `*_22` columns — tract statistics from the American Community Survey, such as `median_hh_income_23` and `pct_hh_no_internet_23`.
- `total_annual_comp_sessions`, `total_annual_wireless_sessions`, `number_ap` — null on every row.

## Data quality & usage notes

- Remove the `1400000US` prefix from `census_tract_id` for the 11-digit tract GEOID.
- Some tract statistics are null or zero where the tract population is zero.

## Example queries

Sites without public Wi-Fi:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT site_name, program_type, current_internet_speed_mbps
FROM read_parquet(getvariable('base') || '/economy/free_wifi_locations/free_wifi_locations.parquet')
WHERE public_wifi_available = 'N';
```

## Versions

`free_wifi_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/free-wifi/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
