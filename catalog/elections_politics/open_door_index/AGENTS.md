# AGENTS.md — Open Door Index

Guidance for AI agents and LLMs working with this collection.

## Overview

Whether Philadelphia City Council and ten city boards and commissions document nine practices that let Disabled residents take part in public meetings. Each row is one practice for one public body, with the finding, its sources and the date of the check. This is an independent project, not an official City dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/open_door_index/open_door_index.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one practice for one public body. `body_id` and `practice_id` together
are unique. The publisher's [data dictionary](https://github.com/meyeringn/philly-civic-data/blob/main/DATA_DICTIONARY.md) defines the columns, and
`table:columns` in `collection.json` repeats the definitions.

- `body_id`, `body` — the public body.
- `practice_id`, `practice` — the practice, such as `captions` for "Live captions".
- `status` — `Met`, `Partial`, `Not found` or `Not yet audited`. The dictionary says
  that "Only "Met" counts toward a score; "Partial" is shown but not counted."
- `finding` — a sentence on what the check found.
- `sources` — one or more URLs, separated by a space.
- `checked` — the date of the last check of the finding.

## Data quality & usage notes

- `Not found` does not mean that the practice never happens. OpenDataPhilly says that
  it "means the practice was not documented in the materials reviewed".
- OpenDataPhilly says that "The author chairs one of the bodies covered, the Mayor's
  Commission on People with Disabilities, which is scored by the same rules."
- Leave out `Not yet audited` rows before you compare bodies.
- The table has no geometry.

## Example queries

The practices that each public body documents:

```sql
INSTALL httpfs; LOAD httpfs;
SELECT body,
       count(*) FILTER (status = 'Met') AS met,
       count(*) FILTER (status = 'Partial') AS partly_met,
       count(*) FILTER (status = 'Not yet audited') AS not_audited
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/elections_politics/open_door_index/open_door_index.parquet')
GROUP BY body ORDER BY met DESC, body;
```

The bodies that document remote participation, with the finding:

```sql
INSTALL httpfs; LOAD httpfs;
SELECT body, status, finding, string_split(sources, ' ') AS source_pages
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/elections_politics/open_door_index/open_door_index.parquet')
WHERE practice_id = 'remote' AND status IN ('Met', 'Partial')
ORDER BY body;
```

## Versions

`open_door_index.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is when findings are checked again ([source](https://opendataphilly.org/datasets/open-door-index/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
