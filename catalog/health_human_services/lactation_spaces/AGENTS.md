# AGENTS.md — City-Owned Public Lactation Spaces

Guidance for AI agents and LLMs working with this collection.

## Overview

An app and dataset of lactation spaces owned by the City of Philadelphia available to the public.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/lactation_spaces/lactation_spaces.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one lactation space in a City building.

- `department_name`, `department_acronym` — the department, such as `PDPH` or `FJD`.
- `building_name`, `street_address`, `floor`, `room_number`, `zipcode` — the location.
- `bin` — the building identification number. Every value matches `bin` in `li_building_footprints`.
- `room_type` — such as `Office`, `Dedicated Lactation Room` or `Mamava Lactation Pod`.
- `dedicated_space`, `private_locked_room`, `running_water`, `microwave`, `refrigerator`, `mirror`, `wipes_and_sanitizer` — the amenities, as `Yes`, `No`, `Yes nearby` and similar text.
- `operating_hours` — free text.
- `contact_name`, `contact_phone`, `contact_email`, `contact_person_title`, `building_management_entity` — contacts.
- Several columns hold the same value on every row, such as `public_use` and `seating`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT l.building_name, l.room_type, b.bin
FROM read_parquet(getvariable('base') || '/health_human_services/lactation_spaces/lactation_spaces.parquet') l
JOIN read_parquet(getvariable('base') || '/property/li_building_footprints/li_building_footprints.parquet') b
  ON b.bin = l.bin
ORDER BY 1 LIMIT 10;
```

## Versions

`lactation_spaces.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/lactation-spaces/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
