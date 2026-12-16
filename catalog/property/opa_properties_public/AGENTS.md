# AGENTS.md — OPA Properties

Guidance for AI agents and LLMs working with this collection.

## Overview

Property characteristics and assessments "from the Office of Property Assessment for all properties in Philadelphia". OPA notes that some values "may not yet reflect the data used to calculate the most recent tax year's property value."

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/opa_properties_public/opa_properties_public.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `parcel_number` — the OPA account number, unique per row. It is the key that the L&I tables call `opa_account_num`, and `vacant_indicators_bldg` calls `opa_id`.
- `pin` — unique per row. Most values match `pin` in `dor_parcel`, which joins a property to its parcel polygon.
- `location`, `house_number`, `street_direction`, `street_name`, `street_designation`, `unit` — the property address.
- `owner_1`, `owner_2`, `mailing_*` — the owner of record and the mailing address.
- `market_value`, `taxable_land`, `taxable_building`, `exempt_land`, `exempt_building`, `homestead_exemption` — the assessment, in dollars.
- `category_code_description` — `SINGLE FAMILY`, `MULTI FAMILY`, `VACANT LAND`, `MIXED USE`, `COMMERCIAL`, and others.
- `building_code_description` and `building_code_description_new` — two building classifications. The new one is null on more rows.
- `sale_date`, `sale_price`, `recording_date` — the last recorded sale.
- `year_built` — text. `year_built_estimate` is `Y` on most rows.
- `zoning`, `geographic_ward`, `census_tract`, `zip_code` — location codes. `census_tract` has no leading zeros.
- `cross_reference`, `date_exterior_condition`, `mailing_address_2`, `market_value_date`, `site_type`, `unfinished`, `utility`, `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A large share of rows have a `sale_price` of `0` or `1`. These are nominal transfers, not market sales. Filter them before you compute sale prices.

`sale_date` has some impossible values, such as years before the City existed.

A few rows have no geometry.

The City states that some values "may not yet reflect the data used to calculate the most recent tax year's property value".

## Example queries

Median market value by category:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT category_code_description, median(market_value) AS median_value
FROM read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

Properties with their parcel polygon:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT o.parcel_number, o.location, o.market_value, d.geometry
FROM read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
JOIN read_parquet(getvariable('base') || '/property/dor_parcel/dor_parcel.parquet') d USING (pin)
LIMIT 10;
```

## Versions

`opa_properties_public.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/philadelphia-properties-and-assessment-history/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
