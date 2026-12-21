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

## Versions

`red_light_camera_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/red-light-cameras/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
