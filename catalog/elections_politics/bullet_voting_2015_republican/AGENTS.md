# AGENTS.md — Bullet Voting 2015: Republican Primary

Guidance for AI agents and LLMs working with this collection.

## Overview

Each voter is allowed to select up to five candidates for City Council At-Large. When a voter chooses only one candidate, it is known as 'bullet voting'.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/bullet_voting_2015_republican/bullet_voting_2015_republican.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Bullet votes in the 2015 Republican primary for City Council At-Large, from the City's bullet-voting analysis. A report table, not a tidy table. The source sheet has several blocks side by side, so most columns have generated names such as `column002`. Read the source sheet layout before you use a column.

- `column00` — unique on every row, such as `1 - 1`. Null on some rows.
- `# of Votes per Voter` — such as `0`, `1` or `2`. Null on some rows.
- `column02` — from `0` to `3781`. Null on some rows.
- `column03` — from `0` to `2523`. Null on some rows.
- `column04` — from `0` to `3535`. Null on some rows.
- `column05` — from `0` to `1340`. Null on some rows.
- `column06` — from `0` to `4866`. Null on some rows.
- `Bullet Votes Per Candidate` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column08` — such as `1`, `2` or `4`. `1` is most rows. Null on most rows.
- `column09` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column10` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column11` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column12` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column13` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column14` — one of `1`, `3` or `Write-in`. `1` is most rows. Null on most rows.
- `Double Bullet Pairs` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column16` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column17` — such as `1`, `2` or `108`. `1` is most rows. Null on most rows.
- `column18` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column19` — such as `1`, `2` or `87`. `1` is most rows. Null on most rows.
- `column20` — such as `1`, `2` or `110`. `1` is most rows. Null on most rows.
- `column21` — such as `1`, `2` or `77`. `1` is most rows. Null on most rows.
- `column22` — one of `1`, `19` or `Williams Tinney`. `1` is most rows. Null on most rows.
- `column23` — one of `1`, `20` or `Williams O'Brien`. `1` is most rows. Null on most rows.
- `column24` — one of `1`, `23` or `Williams Taubenberger`. `1` is most rows. Null on most rows.
- `column25` — such as `1`, `2` or `23`. `1` is most rows. Null on most rows.
- `column26` — such as `1`, `2` or `102`. `1` is most rows. Null on most rows.
- `column27` — such as `1`, `2` or `101`. `1` is most rows. Null on most rows.
- `column28` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column29` — such as `1`, `2` or `4`. `1` is most rows. Null on most rows.
- `column30` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column31` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column32` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column33` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column34` — such as `1`, `2` or `71`. `1` is most rows. Null on most rows.
- `column35` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column36` — one of `1`, `2` or `Taubenberger write-in`. Null on most rows.
- `column37` — one of `1`, `2` or `Oh Write In`. Null on most rows.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `column12`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "column12", count(*) AS n
FROM read_parquet(getvariable('base') || '/elections_politics/bullet_voting_2015_republican/bullet_voting_2015_republican.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`bullet_voting_2015_republican.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/bullet-voting-2015/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
