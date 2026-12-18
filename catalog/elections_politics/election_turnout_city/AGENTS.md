# AGENTS.md — Voter Election Registration and Turnout (citywide)

Guidance for AI agents and LLMs working with this collection.

## Overview

The current dataset captures voter registration counts and voter 'turnout', or the percentage of registered voters who voted in each election, since 2015. The data is aggregated at various levels including the political precinct (division), political ward, and city-wide and shows results for different elections (primary, general, special). This collection mirrors the `election_turnout_city` service of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_city/election_turnout_city.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one election. The table has no geometry.

- `election_name` — such as `2023 Primary`. Two special elections in 2015 share the name `2015 Special`, so use `election_date` as the key.
- `election_date` — ISO date text, `YYYY-MM-DD`. It is unique.
- `total_votes` — ballots cast. It equals the sum of `total_votes` in `election_turnout_ward` for every election.
- `registered_voters`, `registered_voters_as_of` — the registration count and its date. The date can be before the election.
- `turnout` — the share of registered voters who voted, from 0 to 1.

## Data quality & usage notes

`turnout` is a ratio here. In the ward and division tables it is an integer. See their notes.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT election_date, election_name, total_votes, round(turnout, 3) AS turnout
FROM read_parquet(getvariable('base') || '/elections_politics/election_turnout_city/election_turnout_city.parquet')
ORDER BY election_date DESC LIMIT 5;
```

## Versions

`election_turnout_city.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/voter-turnout/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
