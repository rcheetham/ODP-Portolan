# AGENTS.md — SEPTA Average Daily Ridership by Route

Guidance for AI agents and LLMs working with this collection.

## Overview

Average daily weekday unlinked passenger trips for each SEPTA route, by month. SEPTA states that it "does not include Regional Rail, Heavy Rail (BSL, MFL, NHSL), or CCT data".

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_ridership_by_route/septa_ridership_by_route.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `Calendar_Year` — the year as text. `Calendar_Month` — the month, `1` to `12`.
- `Route` — the route code. Most codes match `LineAbbr` in `septa_transit_routes`. Twelve do not, such as `School`, `RRD` and `47M`.
- `Average_Daily_Ridership` — average weekday unlinked passenger trips in the month.
- `Source` — `APC`, `MODE_Report_Estimate`, `Traffic` or `Traffic_Estimate`.
- `ObjectId` — the ArcGIS row id.

## Data quality & usage notes

Each route has at most one row per month.

The data excludes Regional Rail, Heavy Rail and CCT. `septa_ridership_by_mode` has those modes.

## Example queries

Busiest routes in the newest month:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

WITH r AS (SELECT * FROM read_parquet(getvariable('base') || '/transportation/septa_ridership_by_route/septa_ridership_by_route.parquet')),
last AS (SELECT Calendar_Year, Calendar_Month FROM r ORDER BY Calendar_Year DESC, Calendar_Month DESC LIMIT 1)
SELECT Route, Average_Daily_Ridership
FROM r JOIN last USING (Calendar_Year, Calendar_Month)
ORDER BY 2 DESC LIMIT 10;
```

Ridership with the route name and length:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT x.Route, t.LineName, round(avg(x.Average_Daily_Ridership)) AS avg_weekday_trips
FROM read_parquet(getvariable('base') || '/transportation/septa_ridership_by_route/septa_ridership_by_route.parquet') x
JOIN read_parquet(getvariable('base') || '/transportation/septa_transit_routes/septa_transit_routes.parquet') t ON t.LineAbbr = x.Route
WHERE x.Calendar_Year = '2025'
GROUP BY ALL ORDER BY 3 DESC LIMIT 10;
```

## Versions

`septa_ridership_by_route.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every six months ([source](https://opendataphilly.org/datasets/septa-ridership-statistics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
