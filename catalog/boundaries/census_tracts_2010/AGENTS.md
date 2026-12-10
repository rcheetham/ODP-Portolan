# AGENTS.md — Census Tracts (2010)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census tracts for the 2010 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher adjusted them to the City's Standard Boundary Format. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_tracts_2010/census_tracts_2010.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `GEOID10` — the 11-digit Census GEOID: state `42`, county `101`, then the 6-digit tract code `TRACTCE10`. Join census data on it.
- `NAME10`, `NAMELSAD10` — the tract number as people write it, such as `"39.01"`.
- `ALAND10`, `AWATER10` — land and water area in square metres, from the Census Bureau.
- `INTPTLAT10`, `INTPTLON10` — the Census internal point, as signed strings such as `"+39.9115196"`.
- `STATEFP10`, `COUNTYFP10`, `MTFCC10`, `FUNCSTAT10` — the same value on every row.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Tracts whose code starts with `98` or `99` are special-use tracts, such as parks and water.

The real estate tax balances by tract use 11-digit GEOIDs too. Most match a 2010 tract. The rest are 2020 tracts or an `Other/Unidentified` row.

## Example queries

Tax balance per 2010 tract, with the tracts that do not match a 2010 GEOID left out:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT t.GEOID10, t.NAMELSAD10, b.balance
FROM read_parquet(getvariable('base') || '/boundaries/census_tracts_2010/census_tracts_2010.parquet') t
JOIN read_parquet(getvariable('base') || '/property/real_estate_tax_balances_census_tract/real_estate_tax_balances_census_tract.parquet') b
  ON b.census_tract = t.GEOID10
ORDER BY b.balance DESC LIMIT 10;
```

## Versions

`census_tracts_2010.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-tracts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
