# AGENTS.md — COVID-19 Test Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

A dataset of COVID-19 testing sites.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid19_testing_sites/covid19_testing_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `testing_location_nameoperator`, `testing_location_address`, `zipcode`, `Neighborhood` — the site.
- `facility_type` — `urgentCare`, `clinic` or `drugstore`.
- `Monday` to `Sunday` — opening hours as free text in several formats.
- `rapid_testing`, `translation_services` — `Yes` or `No`. `pcr_testing`, `uninsured_free_testing` — `yes` or `no`.
- `drive_thruwalk_up` — `dt` or `wu`. `testing_restrictions` — `onlineQuest` or `lowInc`. `Notes` — `noApp` or `schedApp`. `Symptoms` — `symptom` or `asymptom`. `Age` — `pedCare` on every row. The City metadata catalog defines `Symptoms` as "Whether the patient must be exhibiting symptoms in order to be eligible for testing at the site" and `Age` as "The age restrictions for testing at the site". It does not define the codes.
- `Status`, `Visibility` — the same values in two spellings, such as `active` and `Active`.
- `TestingLocation2` and the seven `*_rapid_tests` columns — null on every row.

## Data quality & usage notes

The table is a snapshot from the pandemic. The sites and hours are not current.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT facility_type, count(*) AS sites
FROM read_parquet(getvariable('base') || '/health_human_services/covid19_testing_sites/covid19_testing_sites.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`covid19_testing_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/covid-19-test-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
