# AGENTS.md — SEPTA Elevator Outage History: Logging Check-ins

Guidance for AI agents and LLMs working with this collection.

## Overview

The daily check-ins of the logger that records SEPTA elevator outages. Each row is one check, with the number of elevators that SEPTA's feed listed as out. It shows the gaps in the log. This is an independent record, not an official SEPTA dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_checks/septa_elevator_outage_checks.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one check-in of the logger. `checked_utc` is unique. The publisher's
[data dictionary](https://github.com/meyeringn/philly-civic-data/blob/main/DATA_DICTIONARY.md) defines the columns, and `table:columns` in
`collection.json` repeats the definitions.

- `checked_utc` — the time of the check, in UTC.
- `elevators_out` — the number of elevators that SEPTA's feed listed as out.
- `septa_updated` — the time of the feed's last update, as SEPTA gives it. It has no
  time zone. Every row so far has the same time as `checked_utc`.

## Data quality & usage notes

- The logger keeps about one check-in for each day, at no fixed hour. It also checks at other times, and
  [septa_elevator_outage_history](../septa_elevator_outage_history/AGENTS.md) uses those
  checks, so that table has times that are not in this one.
- Some days have no check-in. That is not a day without outages, and the logger can have
  checked at another time that day. The gap between two check-ins is a better measure.
- `elevators_out` agrees with the number of outages that the history has open at the same
  time. The second example compares them.
- The table has no geometry.

## Example queries

The longest gaps between two check-ins, in hours:

```sql
INSTALL httpfs; LOAD httpfs;
SELECT lag(checked_utc) OVER (ORDER BY checked_utc) AS from_check, checked_utc AS to_check,
       round(date_diff('minute', from_check, to_check) / 60.0, 1) AS hours
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_checks/septa_elevator_outage_checks.parquet')
ORDER BY hours DESC NULLS LAST LIMIT 5;
```

The elevators out at each check-in, and the outages open in the history then:

```sql
INSTALL httpfs; LOAD httpfs;
SELECT c.checked_utc, any_value(c.elevators_out) AS elevators_out, count(h.outage_id) AS open_in_history
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_checks/septa_elevator_outage_checks.parquet') c
LEFT JOIN read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_history/septa_elevator_outage_history.parquet') h
  ON h.first_seen_utc <= c.checked_utc
 AND (h.resolved_seen_utc IS NULL OR h.resolved_seen_utc > c.checked_utc)
GROUP BY c.checked_utc ORDER BY c.checked_utc;
```

## Versions

`septa_elevator_outage_checks.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/septa-elevator-outage-history/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
