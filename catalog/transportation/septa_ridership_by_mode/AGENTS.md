# AGENTS.md — SEPTA Average Daily Ridership by Mode

Guidance for AI agents and LLMs working with this collection.

## Overview

Average daily weekday unlinked passenger trips for each SEPTA mode, by month. SEPTA counts a passenger "every time they board a bus, trolley, or train". SEPTA states that the data "supplement – but do not replace – data provided for official financial or legal reporting requirements".

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_ridership_by_mode/septa_ridership_by_mode.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `Calendar_Year` — the year as text. `Calendar_Month` — the month, `1` to `12`.
- `Mode` — `Bus`, `Trolley`, `Trackless Trolley`, `Heavy Rail`, `Regional Rail` or `CCT`, SEPTA's paratransit service.
- `Average_Daily_Ridership` — average weekday unlinked passenger trips in the month.
- `Source` — `APC` (automatic passenger counters), `Revenue` or `Revenue_Estimate`.
- `ObjectId` — the ArcGIS row id.

## Data quality & usage notes

Each mode has one row per month. The newest year is partial.

The source of the count changes between months and modes. Compare `Source` before you compare two months.

## Example queries

Average weekday trips per mode, by year:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT Calendar_Year, Mode, round(avg(Average_Daily_Ridership)) AS avg_weekday_trips
FROM read_parquet(getvariable('base') || '/transportation/septa_ridership_by_mode/septa_ridership_by_mode.parquet')
GROUP BY ALL
ORDER BY Calendar_Year, Mode;
```

## Versions

`septa_ridership_by_mode.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every six months ([source](https://opendataphilly.org/datasets/septa-ridership-statistics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
