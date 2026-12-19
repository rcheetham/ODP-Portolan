# AGENTS.md — PWD Geotechnical Tests

Guidance for AI agents and LLMs working with this collection.

## Overview

BACKGROUND - The objective of geotechnical testing is to help determine the suitability of a site for green stormwater infrastructure. The tests are used to calculate infiltration rates at proposed green infrastructure locations and evaluate the lithology at depths sufficient to identify any hydraulically limiting layers that would inhibit vertical infiltration and potentially cause lateral flow.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_geotechnical_tests/pwd_geotechnical_tests.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one soil test by the Water Department.

- `facilityid` — the test, as a UUID. It is unique.
- `testtype` — a code such as `BOR` or `MODBORHLPERC`. The City metadata catalog describes six test types: Double Ring Infiltrometer, Modified Borehole Percolation, Borehole Infiltration Bentonite Casing, Borehole Infiltration Direct Push Casing, Infiltration Column Permeability, and Boring. It does not map them to the codes.
- `testdate` — the test date. Null on some rows.
- `testdepth` — the depth of the test.
- `testhead`, `testheadtype` — the test head. Mostly null.
- `observedrate`, `reducedrate` — infiltration rates. Null on many rows.
- `bedrockdepth`, `groundwaterdepth` — depths where found. Mostly null.
- `soil_desc` — free text, such as `concrete, sand`.
- `x_coord`, `y_coord` — longitude and latitude.
- `subtype` — `1` on every row.

## Data quality & usage notes

- One `testdate` is in the 1700s and two are in the future. Treat them as errors.
- `reducedrate` has a negative value. Check rates before you average them.

## Example queries

Tests by type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT testtype, count(*) AS tests, median(observedrate) AS median_rate
FROM read_parquet(getvariable('base') || '/environment/pwd_geotechnical_tests/pwd_geotechnical_tests.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`pwd_geotechnical_tests.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-geotechnical-tests/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
