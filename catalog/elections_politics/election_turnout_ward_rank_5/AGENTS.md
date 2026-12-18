# AGENTS.md — Voter Election Registration and Turnout (top and bottom wards)

Guidance for AI agents and LLMs working with this collection.

## Overview

The current dataset captures voter registration counts and voter 'turnout', or the percentage of registered voters who voted in each election, since 2015. The data is aggregated at various levels including the political precinct (division), political ward, and city-wide and shows results for different elections (primary, general, special). This collection mirrors the `election_turnout_ward_rank_5` service of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_ward_rank_5/election_turnout_ward_rank_5.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one ward that ranks in the top five or bottom five for turnout in one election. The table has no geometry.

- `election_name`, `election_date` — the election.
- `ward` — two-character text with a leading zero.
- `turnout_rank` — `TOP 1` to `TOP 5` or `BOTTOM 1` to `BOTTOM 5`.
- `total_votes`, `registered_voters`, `registered_voters_as_of` — as in `election_turnout_ward`.
- `turnout` — 0 or 1, rounded as in `election_turnout_ward`.

## Data quality & usage notes

- Not every election has all ten ranks. Do not assume ten rows per election.
- The table covers fewer elections than `election_turnout_ward`. Rank `election_turnout_ward` yourself for the others.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT election_date, turnout_rank, ward, round(total_votes / registered_voters, 3) AS turnout
FROM read_parquet(getvariable('base') || '/elections_politics/election_turnout_ward_rank_5/election_turnout_ward_rank_5.parquet')
WHERE election_date = '2024-11-05'
ORDER BY turnout_rank;
```

## Versions

`election_turnout_ward_rank_5.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/voter-turnout/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
