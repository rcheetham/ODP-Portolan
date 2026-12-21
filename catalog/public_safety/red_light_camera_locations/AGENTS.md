# AGENTS.md — Red Light Cameras

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of red light cameras maintained by the Philadelphia Parking Authority.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/red_light_camera_locations/red_light_camera_locations.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one red light camera site. `warnings` and `citations` are the dates the site started to send warnings and citations, as text. The source table has no geometry, so this mirror has none.

- `site_id` — unique on every row, such as `PI001`.
- `intersection` — such as `City Hall`, `Island Ave @ Lindbergh Blvd` or `Roosevelt Blvd @ 9th St`.
- `site_location` — unique on every row, such as `E/B Cottman Ave @ Roosevelt Blvd`.
- `warnings` — such as `06/06/2007 12:00:00 AM`, `10/19/2012 12:00:00 AM` or `11/08/2008 12:00:00 AM`.
- `citations` — such as `08/05/2007 12:00:00 AM`, `01/07/2009 12:00:00 AM` or `12/18/2012 12:00:00 AM`.
- `number_of_approaches` — such as `4`, `6` or `5`.
- `sensor_type` — one of `PLP` or `WVD`. `PLP` is most rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `warnings`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "warnings", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/red_light_camera_locations/red_light_camera_locations.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`red_light_camera_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/red-light-cameras/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
