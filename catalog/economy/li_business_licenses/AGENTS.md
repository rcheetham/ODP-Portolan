# AGENTS.md — L&I Business Licenses

Guidance for AI agents and LLMs working with this collection.

## Overview

"Information regarding applications for licenses required by the City to conduct certain business activities." The data "includes license application type, applicant, property for which the license would be issued, application date, issue date, and expiration date."

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_business_licenses/li_business_licenses.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `licensenum` — the license number, unique per row.
- `licensetype` and `revenuecode` — the kind of license. `Rental` is the most common.
- `licensestatus` — `Active`, `Inactive`, `Closed`, `Expired`, `Revoked` or `Suspended`.
- `initialissuedate`, `mostrecentissuedate`, `expirationdate`, `inactivedate`, `effectivedate` — the license dates.
- `legalname`, `business_name`, `legalfirstname`, `legallastname`, `legalentitytype` — the license holder.
- `ownercontact1*`, `ownercontact2*` — contacts, null on most rows. `ownercontact1state` holds two letters in mixed case, such as `Pe`.
- `numberofunits`, `rentalcategory`, `owneroccupied` — rental details.
- `address`, `zip`, `censustract`, `council_district`, `addressobjectid`, `parcel_id_num` — the licensed property.
- `opa_account_num` — the OPA account. Almost every value matches `parcel_number` in `opa_properties_public`.
- `opa_owner` — the owner from OPA.
- `geocode_x`, `geocode_y` — the City's geocode in the State Plane projection (EPSG:2272, feet). The geometry holds the same point in longitude and latitude.
- `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

Some license dates are impossible, such as a `mostrecentissuedate` in the year 3200 and `expirationdate` values before 1900 or after 2100. Filter by a plausible range before you analyse dates.

Every row without an `address` has no geometry, and so do some rows with one.

One address can hold many licenses. Group by `opa_account_num` to count licensed properties.

## Example queries

Active licenses by type:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT licensetype, count(*) AS licenses
FROM read_parquet(getvariable('base') || '/economy/li_business_licenses/li_business_licenses.parquet')
WHERE licensestatus = 'Active'
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

Active rental licenses with the OPA market value:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT b.licensenum, b.address, b.numberofunits, o.market_value
FROM read_parquet(getvariable('base') || '/economy/li_business_licenses/li_business_licenses.parquet') b
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o ON o.parcel_number = b.opa_account_num
WHERE b.licensetype = 'Rental' AND b.licensestatus = 'Active'
LIMIT 10;
```

## Versions

`li_business_licenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/licenses-and-inspections-business-licenses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
