# AGENTS.md — Impervious Surfaces (2015)

Guidance for AI agents and LLMs working with this collection.

## Overview

Impervious surfaces of Philadelphia, one of the City's planimetric layers drawn from aerial photography. This layer is the 2015 edition.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/impervious_surfaces_2015/impervious_surfaces_2015.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The definitions are quoted from the City's metadata catalog record
[Impervious Surfaces (2015)](https://metadata.phila.gov/#home/datasetdetails/5543868720583086178c4f88/representationdetails/5d1ce304e72d1c0010679a8b/).

- `FCODE` — "Classifies each type of surface". The City lists these codes:

  | Code | Surface | Code | Surface |
  |---|---|---|---|
  | `1000` | Travelways | `2200` | Parking |
  | `1010` | Medians | `2210` | Sidewalks |
  | `1020` | Shoulder | `2220` | Asph/Conc Slabs/Patios |
  | `1200` | Travelway Bridge | `2230` | Driveways |
  | `1210` | Railroad Bridge | `2240` | Alleys |
  | `1220` | Pedestrian Bridge | `2250` | Parking Islands |
  | `1500`–`1540` | Lakes, Ponds, River, Streams, Reservoirs | `2260` | Inground Pools |
  | `1810` | Buildings | `2270` | Large Conc/Asph Ditches |
  | `1820` | Institutional | `2280` | Railroad Ballast |
  | `1830` | Tanks | `2400` | Marsh |
  | `1840` | Building Center Polygons | `9999` | Neatlines |

- `SHAPE_AREA`, `SHAPE_LEN` — the area in square feet and the perimeter in
  feet, in the source's Pennsylvania South (ftUS) coordinates. `SHAPE_AREA`
  matches the area of `geometry` in that system.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- The file holds only `FCODE` and the shape fields. The City record also
  lists `SOURCE`, `UPDATED` and `DATE_UPDAT`, which tell whether a feature was
  updated from the 2004 planimetrics. The PASDA download does not include them.
- The codes `2300` and `2310` occur in the data, but the City list does not
  define them.
- Code `9999` (Neatlines) covers more area than any surface code. Exclude it
  when you measure impervious area.
- The water codes in the data are only `1520` (River).

## Example queries

The area of each surface code, in square miles, without the neatlines:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "FCODE", count(*) AS features,
       round(sum(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', always_xy := true))) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/environment/impervious_surfaces_2015/impervious_surfaces_2015.parquet')
WHERE "FCODE" <> 9999
GROUP BY 1 ORDER BY 3 DESC;
```

The surfaces that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "FCODE"
FROM read_parquet(getvariable('base') || '/environment/impervious_surfaces_2015/impervious_surfaces_2015.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`impervious_surfaces_2015.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/impervious-surfaces/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
