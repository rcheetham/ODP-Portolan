# AGENTS.md — SEPTA Elevator Outage History

Guidance for AI agents and LLMs working with this collection.

## Overview

A history of the elevator outages in SEPTA's public elevator outage feed, which keeps no history of its own. Each row is one outage, with the line, station, elevator, SEPTA's message to riders, and the first and last checks that saw it. This is an independent record, not an official SEPTA dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_history/septa_elevator_outage_history.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one outage. `outage_id` and `first_seen_utc` together are unique. The
publisher's [data dictionary](https://github.com/meyeringn/philly-civic-data/blob/main/DATA_DICTIONARY.md) defines the columns, and `table:columns` in
`collection.json` repeats the definitions.

- `outage_id` — the line, station and elevator, joined with ` | `. It names an
  elevator, not an outage. An elevator with several outages has several rows.
- `line`, `station`, `elevator` — as SEPTA names them.
- `message` — SEPTA's access message for riders.
- `alternate_url` — SEPTA's page of alternate routes for the line.
- `first_seen_utc`, `last_confirmed_out_utc` — the first and last checks that saw the
  elevator out.
- `resolved_seen_utc` — the first check that saw it back in service. Null while the
  outage is open.
- `status` — `open` or `resolved`.
- `out_before_logging_began` — true if the elevator was out at the first check. The
  source file writes `yes` and `no`.

## Data quality & usage notes

- The times are the times of checks, not of the outage. The dictionary says that "Checks
  run hours apart, not continuously, so the true start and end of an outage fall between
  the times recorded." The log can miss a short outage.
- For an outage with `out_before_logging_began`, the real start is earlier than
  `first_seen_utc`. Leave these rows out of a duration.
- The times are in UTC. Convert them to `America/New_York` before you group by day.
- [septa_elevator_outage_checks](../septa_elevator_outage_checks/AGENTS.md) lists
  about one check-in for each day. Use it to find the long gaps between check-ins.
- The log is not a list of all elevators. An elevator with no outage is not in it.
- The table has no geometry.

## Example queries

The elevators with the most outages:

```sql
INSTALL httpfs; LOAD httpfs;
SELECT line, station, elevator, count(*) AS outages
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_history/septa_elevator_outage_history.parquet')
GROUP BY ALL ORDER BY outages DESC, line, station, elevator LIMIT 10;
```

The shortest and longest possible length of each resolved outage, in hours:

```sql
INSTALL httpfs; LOAD httpfs;
WITH outages AS (
  SELECT *, (SELECT max(o.checked_utc)
             FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_checks/septa_elevator_outage_checks.parquet') o
             WHERE o.checked_utc < h.first_seen_utc) AS check_before
  FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_elevator_outage_history/septa_elevator_outage_history.parquet') h
  WHERE status = 'resolved' AND NOT out_before_logging_began
)
SELECT line, station, elevator, first_seen_utc,
       round(date_diff('minute', first_seen_utc, last_confirmed_out_utc) / 60.0, 1) AS at_least_hours,
       round(date_diff('minute', check_before, resolved_seen_utc) / 60.0, 1) AS at_most_hours
FROM outages ORDER BY at_least_hours DESC LIMIT 10;
```

## Versions

`septa_elevator_outage_history.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/septa-elevator-outage-history/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
