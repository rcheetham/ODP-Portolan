# AGENTS.md — SEPTA Regional Rail Station Summary

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA describes this file as "a snapshot of Regional Rail ridership across various stations from 2017 to 2024". SEPTA's Traffic Department counts riders by hand every other year, on one representative weekday, Saturday and Sunday. SEPTA collected no data in 2020 or 2021. The 2024 figures are estimates from the 2023 census, adjusted with 2024 revenue trends.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_regional_rail_station_summary/septa_regional_rail_station_summary.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `Year` — the census year as text: `2017`, `2019`, `2022`, `2023` or `2024`.
- `Source` — `Census` for a counted year. `Census_Estimate` for every row of `2024`, which SEPTA estimated.
- `Service_Ty` — `Weekday`, `Saturday` or `Sunday`.
- `Direction` — `Inbound` or `Outbound`. A single space at `30th Street Station`, `Jefferson` and `Suburban Station`.
- `Boards`, `Leaves` — riders who board and leave the train at the station that day.
- `Line` — the line. The names are not consistent: `Manyunk/Norristown` and `Manayunk/Norristown` both occur, and so do `Bala Cynwyd` and `Cynwyd`. `Trunk` is also a value.
- `Station`, `Stop_ID` — the station. `Stop_ID` does not match `Stop_ID` in `septa_transit_stops`.
- `Latitude`, `Longitude` — the station position, as numbers.

## Data quality & usage notes

One row is one station, line, year, day type and direction. A station on more than one line has rows for each line. Sum over `Line` and `Direction` for a station total.

`30th Street Station`, `Jefferson` and `Suburban Station` have only rows with a blank `Direction`. Each of those rows holds the same number in `Boards` and `Leaves`.

The point positions repeat across years. A map shows one dot per station.

## Example queries

Weekday boardings per station, by year:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Station, Year, sum(Boards) AS boards
FROM read_parquet(getvariable('base') || '/transportation/septa_regional_rail_station_summary/septa_regional_rail_station_summary.parquet')
WHERE Service_Ty = 'Weekday'
GROUP BY ALL
ORDER BY Station, Year
LIMIT 20;
```

Change in weekday boardings from 2019 to 2023:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Station,
  sum(Boards) FILTER (WHERE Year = '2019') AS y2019,
  sum(Boards) FILTER (WHERE Year = '2023') AS y2023
FROM read_parquet(getvariable('base') || '/transportation/septa_regional_rail_station_summary/septa_regional_rail_station_summary.parquet')
WHERE Service_Ty = 'Weekday'
GROUP BY Station
ORDER BY y2019 DESC NULLS LAST
LIMIT 10;
```

## Versions

`septa_regional_rail_station_summary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every six months ([source](https://opendataphilly.org/datasets/septa-ridership-statistics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
