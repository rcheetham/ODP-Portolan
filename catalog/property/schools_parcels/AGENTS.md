# AGENTS.md — Schools Parcels

Guidance for AI agents and LLMs working with this collection.

## Overview

The parcel locations of public (School District of Philadelphia), charter, private and archdiocesan schools in the City of Philadelphia. Please keep in mind that this data, particularly with regards to enrollment, is constantly changing or is not publicly available.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/schools_parcels/schools_parcels.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is the parcel of one school. The columns are the same as in `schools`.

## Data quality & usage notes

- Join to `schools` on `school_name_label` and `street_address`. Almost every school point is inside its parcel.
- Some identifiers that are set in `schools` are null here, such as `location_id` and `school_name`. Take identifiers from `schools`.

## Example queries

The largest school parcels:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT school_name_label, type_specific, ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', always_xy := true)) / 43560 AS acres
FROM read_parquet(getvariable('base') || '/property/schools_parcels/schools_parcels.parquet')
ORDER BY 3 DESC LIMIT 5;
```

## Versions

`schools_parcels.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/schools-parcels/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
