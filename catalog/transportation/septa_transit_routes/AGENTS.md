# AGENTS.md — SEPTA Transit Routes

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA transit routes, one line per route.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_transit_routes/septa_transit_routes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `LineAbbr` — the route code, unique per row. `Line` in `septa_transit_stops` and most `Route` values in `septa_ridership_by_route` match it.
- `LineName` — the route name, with SEPTA's abbreviations.
- `TTZeroDir`, `TTOneDir` — the destination in each direction. `tpField020`, `tpField021` — the direction names, such as `Northbound`.
- `RevenueNo` — mixes `City`, `SUB`, `SUBURBAN`, `S` and a blank.
- `Div1` to `Div4`, `tpField00`, `tpField01`, `DirNum0`, `DirNum1` — SEPTA codes with no published definition. `Div4` holds only a single space.
- `Shape__Length` — length in the publisher's projected units. Do not use it as miles.

## Data quality & usage notes

Three routes have no geometry: `88S`, `HRS`, and `B`. Filter `geometry IS NOT NULL` before a spatial operation.

Text fields use a single space, not a null, for no value.

## Example queries

Route length in miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT LineAbbr, LineName, round(sum(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/septa_transit_routes/septa_transit_routes.parquet')
WHERE geometry IS NOT NULL
GROUP BY ALL ORDER BY miles DESC LIMIT 10;
```

Stops per route, from the stops layer:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT r.LineAbbr, r.LineName, count(DISTINCT s.Stop_ID) AS stops
FROM read_parquet(getvariable('base') || '/transportation/septa_transit_routes/septa_transit_routes.parquet') r
JOIN read_parquet(getvariable('base') || '/transportation/septa_transit_stops/septa_transit_stops.parquet') s ON s.Line = r.LineAbbr
GROUP BY ALL ORDER BY stops DESC LIMIT 10;
```

## Versions

`septa_transit_routes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/septa-routes-stops-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
