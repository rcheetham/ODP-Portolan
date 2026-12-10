# AGENTS.md — Bike Network

Guidance for AI agents and LLMs working with this collection.

## Overview

The network of streets with bike lanes and streets considered bicycle-friendly, from the Streets Department.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/bike_network/bike_network.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `seg_id` — the street centerline segment the facility runs on. Almost every value joins to `street_centerline.seg_id`. `0` means no segment.
- `bikewaytyp` — the facility type: `Painted Bike Lane`, `Sharrow`, `On-Street Separated Bike Lane`, `Raised Separated Bike Lane`, and others.
- `facityp` — the type in three groups: `Painted`, `Advisory/Shared`, `Separated`.
- `change` — `New`, `Restripe`, or `Upgrade`, with `pavingyear` the year as a string.
- `bikeside`, `bikeflow`, `grouping` — which side of the street, and the direction relative to traffic.
- `hqbn`, `nbikeway`, `loc` — Yes/No and On-Street/Off-Street flags.
- `shape_leng` — length from the publisher's projected data. `0` on the rows with no geometry.

## Data quality & usage notes

A few rows have no geometry. Filter `geometry IS NOT NULL` before a spatial operation.

## Example queries

Miles by facility type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT facityp, round(sum(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/bike_network/bike_network.parquet')
WHERE geometry IS NOT NULL
GROUP BY 1 ORDER BY 2 DESC;
```

Street names and maintaining agency for each facility, from the centerline:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT s.stname, s.responsibl, b.bikewaytyp
FROM read_parquet(getvariable('base') || '/transportation/bike_network/bike_network.parquet') b
JOIN read_parquet(getvariable('base') || '/transportation/street_centerline/street_centerline.parquet') s USING (seg_id)
LIMIT 10;
```

## Versions

`bike_network.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/bike-network/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
