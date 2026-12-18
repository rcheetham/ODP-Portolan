# AGENTS.md — Schools

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes points identifying public schools, charter schools, many private schools, school annexes, and athletic fields and facilities. The types of data were extended from previous schools layers in order to assist the Streets Department in their school signage and crosswalk initiatives.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/schools/schools.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one school.

- `school_name_label` — the school name used for labels. `school_name` is null on some rows.
- `location_id`, `school_num` — School District identifiers, for district and some charter schools. Null for others.
- `aun` — the Pennsylvania Administrative Unit Number, as a decimal number.
- `street_address`, `zip_code`, `phone_number` — contact details.
- `grade_level`, `grade_org` — such as `ELEMENTARY/MIDDLE` and `K-8`.
- `enrollment` — enrolled students. Null on some rows.
- `type`, `type_specific` — `DISTRICT`, `CHARTER`, `PRIVATE`, `ARCHDIOCESE` or one other value.

## Data quality & usage notes

- One `enrollment` value is far larger than any other school. Check the maximum before you sum enrollment.
- `schools_parcels` holds the parcel polygon for each school. The two tables join one to one on `school_name_label` and `street_address`.

## Example queries

Schools by type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT type_specific, count(*) AS schools
FROM read_parquet(getvariable('base') || '/property/schools/schools.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`schools.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/schools/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
