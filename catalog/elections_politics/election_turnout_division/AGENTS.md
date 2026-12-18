# AGENTS.md — Voter Election Registration and Turnout (by division)

Guidance for AI agents and LLMs working with this collection.

## Overview

The current dataset captures voter registration counts and voter 'turnout', or the percentage of registered voters who voted in each election, since 2015. The data is aggregated at various levels including the political precinct (division), political ward, and city-wide and shows results for different elections (primary, general, special). This collection mirrors the `election_turnout_division` service of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_division/election_turnout_division.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one division in one election. The table has no geometry.

- `election_name`, `election_date` — the election. Use `election_date` as the key.
- `precinct_code` — the ward and division as four characters, such as `0101`. It always equals `ward || division`.
- `precinct_name` — the same with a hyphen, such as `01-01`.
- `ward`, `division` — two-character text with a leading zero.
- `total_votes` — ballots cast.
- `registered_voters`, `registered_voters_as_of` — the registration count and its date.
- `turnout` — 0 or 1. See the notes.

## Data quality & usage notes

- The City's service stores `turnout` as an integer, so the ratio is rounded. A row has `1` when at least half of registered voters voted. Compute the ratio as `total_votes / registered_voters`.
- Some divisions have more votes than registered voters, so the computed ratio can exceed 1.
- Join `precinct_code` to `division_num` in `political_divisions` for the division boundary. Keep the leading zeros.

## Example queries

Turnout by ward for the newest election:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ward, sum(total_votes) AS votes,
       round(sum(total_votes) / sum(registered_voters), 3) AS turnout
FROM read_parquet(getvariable('base') || '/elections_politics/election_turnout_division/election_turnout_division.parquet')
WHERE election_date = (SELECT max(election_date)
  FROM read_parquet(getvariable('base') || '/elections_politics/election_turnout_division/election_turnout_division.parquet'))
GROUP BY 1 ORDER BY 3 DESC LIMIT 5;
```

## Versions

`election_turnout_division.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/voter-turnout/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
