# AGENTS.md — Bullet Voting 2015: Democratic Primary

Guidance for AI agents and LLMs working with this collection.

## Overview

Each voter is allowed to select up to five candidates for City Council At-Large. When a voter chooses only one candidate, it is known as 'bullet voting'.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/bullet_voting_2015_democratic/bullet_voting_2015_democratic.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Bullet votes in the 2015 Democratic primary for City Council At-Large, from the City's bullet-voting analysis. A report table, not a tidy table. The source sheet has several blocks side by side, so most columns have generated names such as `column002`. Read the source sheet layout before you use a column.

- `column000` — unique on every row, such as `1 - 1`. Null on some rows.
- `# of Votes per Voter` — from `0` to `46811`. Null on some rows.
- `column002` — from `0` to `54444`. Null on some rows.
- `column003` — from `0` to `21161`. Null on some rows.
- `column004` — from `0` to `20727`. Null on some rows.
- `column005` — from `0` to `17686`. Null on some rows.
- `column006` — from `0` to `80963`. Null on some rows.
- `Bullet Votes Per Candidate` — such as `1`, `2` or `3`. Null on most rows.
- `column008` — such as `1`, `2` or `3`. Null on most rows.
- `column009` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column010` — such as `1`, `2` or `3`. Null on some rows.
- `column011` — such as `3`, `2` or `4`. Null on some rows.
- `column012` — such as `2`, `1` or `3`. Null on some rows.
- `column013` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column014` — such as `1`, `2` or `3`. Null on some rows.
- `column015` — such as `1`, `2` or `3`. Null on most rows.
- `column016` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column017` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column018` — such as `1`, `2` or `3`. Null on some rows.
- `column019` — such as `1`, `2` or `3`. Null on some rows.
- `column020` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column021` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column022` — such as `1`, `2` or `3`. Null on some rows.
- `column023` — one of `1`, `6` or `Write in`. `1` is most rows. Null on most rows.
- `Double Bullet Pairs` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column025` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column026` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column027` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column028` — such as `1`, `2` or `3`. Null on most rows.
- `column029` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column030` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column031` — such as `1`, `2` or `26`. `1` is most rows. Null on most rows.
- `column032` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column033` — one of `1`, `26` or `Wyatt Cohen`. `1` is most rows. Null on most rows.
- `column034` — such as `1`, `2` or `117`. `1` is most rows. Null on most rows.
- `column035` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column036` — one of `1`, `29` or `Steinke Goode`. `1` is most rows. Null on most rows.
- `column037` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column038` — such as `1`, `2` or `175`. `1` is most rows. Null on most rows.
- `column039` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column040` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column041` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column042` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column043` — such as `1`, `2` or `3`. Null on most rows.
- `column044` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column045` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column046` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column047` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column048` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column049` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column050` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column051` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column052` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column053` — such as `1`, `2` or `36`. `1` is most rows. Null on most rows.
- `column054` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column055` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column056` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column057` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column058` — one of `1`, `42` or `Domb Aument Loughrey`. `1` is most rows. Null on most rows.
- `column059` — such as `1`, `2` or `5`. `1` is most rows. Null on most rows.
- `column060` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column061` — such as `1`, `2` or `22`. `1` is most rows. Null on most rows.
- `column062` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column063` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column064` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column065` — such as `1`, `2` or `4`. `1` is most rows. Null on most rows.
- `column066` — such as `1`, `2` or `190`. `1` is most rows. Null on most rows.
- `column067` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column068` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column069` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column070` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column071` — such as `1`, `2` or `143`. `1` is most rows. Null on most rows.
- `column072` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column073` — such as `1`, `2` or `29`. `1` is most rows. Null on most rows.
- `column074` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column075` — such as `1`, `2` or `47`. `1` is most rows. Null on most rows.
- `column076` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column077` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column078` — one of `1`, `3` or `Cohen Cain`. `1` is most rows. Null on most rows.
- `column079` — such as `1`, `2` or `4`. `1` is most rows. Null on most rows.
- `column080` — such as `1`, `2` or `68`. `1` is most rows. Null on most rows.
- `column081` — such as `1`, `2` or `29`. `1` is most rows. Null on most rows.
- `column082` — such as `1`, `2` or `140`. `1` is most rows. Null on most rows.
- `column083` — such as `1`, `2` or `109`. `1` is most rows. Null on most rows.
- `column084` — one of `1`, `22` or `Cain Aument-Loughrey`. `1` is most rows. Null on most rows.
- `column085` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column086` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column087` — such as `1`, `2` or `40`. `1` is most rows. Null on most rows.
- `column088` — such as `1`, `2` or `75`. `1` is most rows. Null on most rows.
- `column089` — one of `1`, `27` or `Ayers Steinke`. `1` is most rows. Null on most rows.
- `column090` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column091` — such as `1`, `2` or `0`. `1` is most rows. Null on most rows.
- `column092` — such as `1`, `2` or `7`. `1` is most rows. Null on most rows.
- `column093` — such as `1`, `2` or `110`. `1` is most rows. Null on most rows.
- `column094` — such as `1`, `2` or `137`. `1` is most rows. Null on most rows.
- `column095` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column096` — such as `1`, `2` or `4`. `1` is most rows. Null on most rows.
- `column097` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column098` — such as `1`, `2` or `66`. `1` is most rows. Null on most rows.
- `column099` — such as `1`, `2` or `26`. `1` is most rows. Null on most rows.
- `column100` — one of `1`, `30` or `Cain Rizzo`. `1` is most rows. Null on most rows.
- `column101` — such as `1`, `2` or `56`. `1` is most rows. Null on most rows.
- `column102` — such as `1`, `2` or `56`. `1` is most rows. Null on most rows.
- `column103` — such as `1`, `2` or `ml`. `1` is most rows. Null on most rows.
- `column104` — such as `1`, `2` or `165`. `1` is most rows. Null on most rows.
- `column105` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column106` — such as `1`, `2` or `4`. `1` is most rows. Null on most rows.
- `column107` — such as `1`, `2` or `27`. `1` is most rows. Null on most rows.
- `column108` — one of `1`, `13` or `Alexander Rizzo`. `1` is most rows. Null on most rows.
- `column109` — such as `1`, `12` or `2`. `1` is most rows. Null on most rows.
- `column110` — such as `1`, `2` or `22`. `1` is most rows. Null on most rows.
- `column111` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column112` — such as `1`, `2` or `35`. `1` is most rows. Null on most rows.
- `column113` — one of `1`, `15` or `Steinke Aument-Loughrey`. `1` is most rows. Null on most rows.
- `column114` — one of `1`, `17` or `Cain Steinke`. `1` is most rows. Null on most rows.
- `column115` — such as `1`, `2` or `44`. `1` is most rows. Null on most rows.
- `column116` — one of `1`, `18` or `Aument-Loughrey Thomas`. `1` is most rows. Null on most rows.
- `column117` — such as `1`, `3` or `2`. `1` is most rows. Null on most rows.
- `column118` — such as `1`, `2` or `106`. `1` is most rows. Null on most rows.
- `column119` — one of `1`, `27` or `Alexander Neilson`. `1` is most rows. Null on most rows.
- `column120` — one of `1`, `14` or `Alexander Cohen`. `1` is most rows. Null on most rows.
- `column121` — such as `1`, `2` or `37`. `1` is most rows. Null on most rows.
- `column122` — such as `1`, `0` or `37`. `1` is most rows. Null on most rows.
- `column123` — such as `1`, `2` or `125`. `1` is most rows. Null on most rows.
- `column124` — such as `1`, `2` or `27`. `1` is most rows. Null on most rows.
- `column125` — one of `1`, `14` or `Cain Greenlee`. `1` is most rows. Null on most rows.
- `column126` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `column127` — such as `1`, `2` or `50`. `1` is most rows. Null on most rows.
- `column128` — such as `1`, `2` or `73`. `1` is most rows. Null on most rows.
- `column129` — such as `1`, `0` or `2`. `1` is most rows. Null on most rows.
- `column130` — one of `1` or `Reynolds-Brown Green`. `1` is most rows. Null on most rows.
- `column131` — one of `1` or `Gym Write-in`. `1` is most rows. Null on most rows.
- `column132` — such as `1`, `2` or `32`. `1` is most rows. Null on most rows.
- `column133` — one of `1`, `29` or `Cain Cohen`. `1` is most rows. Null on most rows.
- `column134` — one of `1`, `13` or `Alexander Steinke`. `1` is most rows. Null on most rows.
- `column135` — one of `1`, `7` or `Wyatt Aument-Loughrey`. `1` is most rows. Null on most rows.
- `column136` — one of `1`, `19` or `Cain Neilson`. `1` is most rows. Null on most rows.
- `column137` — one of `1` or `Rizzo Write-in`. `1` is most rows. Null on most rows.
- `column138` — one of `1`, `3` or `Alexander Greenlee`. `1` is most rows. Null on most rows.
- `column139` — such as `1`, `2` or `8`. Null on most rows.
- `column140` — unique on every row, such as `1`. Null on most rows.
- `column141` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column142` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column143` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column144` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column145` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column146` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column147` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `column148` — such as `0`, `1` or `12`. `0` is most rows. Null on some rows.
- `column149` — unique on every row, such as `1`. Null on most rows.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `column055`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "column055", count(*) AS n
FROM read_parquet(getvariable('base') || '/elections_politics/bullet_voting_2015_democratic/bullet_voting_2015_democratic.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`bullet_voting_2015_democratic.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/bullet-voting-2015/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
