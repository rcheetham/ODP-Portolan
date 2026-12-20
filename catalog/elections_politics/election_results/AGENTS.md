# AGENTS.md — Election Results

Guidance for AI agents and LLMs working with this collection.

## Overview

The City Commissioners publish "Certified election results for both primary and general elections." Each row is one candidate or ballot choice in one contest in one division, from 2013 on.

## Accessing the data

The rows are split into one Parquet file per year of `election_date`, at
`year=<YYYY>/election_results.parquet`. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_results/year=2024/election_results.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/elections_politics/election_results/year=*/election_results.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `election_date`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

## Schema & field notes

One row is one candidate or ballot choice in one contest in one division, for one election.

- `election_name` — such as `2024 General`, `2024 Primary` or `2024 Special`. Its year always matches `election_date`.
- `election_date` — the election day as text, `YYYY-MM-DD`. It sets the year file.
- `precinct_code` — four digits: the ward and the division, each padded to two digits, such as `0103`. It matches `division_num` in `political_divisions` and `precinct` in `polling_places`. A few codes are not divisions. See the notes below.
- `precinct_name` — the same code as `WW-DD`, such as `01-03`, or the name of a congressional district.
- `ward`, `division` — the two halves of `precinct_code` as text. Null on the congressional district rows.
- `contest_name` — the office or question, such as `PRESIDENT AND VICE-PRESIDENT OF THE UNITED STATES` or `QUESTION #1`. The `BALLOTS CAST ...` contests are turnout, not votes for a candidate.
- `contest_type` — `General Contest`, `Democratic Contest` or `Republican Contest`. A primary has one contest per party. Null on the turnout rows. The 2014 Primary special election for Council at Large also has `LIBERTARIAN` and `(BLANK)`.
- `candidate_name` — the candidate, `WRITE-IN`, or `YES` and `NO` for a retention or ballot question. Null on the turnout rows. Names are upper case.
- `candidate_party` — a party code such as `DEM`, `REP`, `LIB` or `GRN`. Null for write-ins, ballot questions, turnout rows and some candidates.
- `total_votes` — the votes for that choice in that division. It equals the sum of `election_day_votes`, `mail_votes`, `provisional_votes` and `absentee_votes` on every row, when a null part counts as zero.
- `election_day_votes`, `provisional_votes` — never null.
- `mail_votes` — null before 2020, and on the 2020 Special.
- `absentee_votes` — null from the 2020 General on.
- `recount_status` — `RECOUNT` on the rows of two contests: Judge of the Commonwealth Court in the 2021 General, and United States Senator in the 2022 Primary. Null elsewhere.
- `objectid` — the row id in the City's service. It is not stable across versions.

## Data quality & usage notes

The City last edited the service on 20 December 2024. It holds no 2025 elections yet.

Do not sum `total_votes` over a whole election. Each contest counts each voter again, and the `BALLOTS CAST ...` rows count ballots, not votes. Sum within one `contest_name`, and leave out the rows with a null `candidate_name` unless you want turnout. `BALLOTS CAST TOTAL` gives the turnout of each division.

In each primary and general of 2020, 2022 and 2024, some rows have a `precinct_code` of `9200`, `9222`, `9300`, `9333`, `9500` or `9555`, a null `ward` and `division`, and a `precinct_name` that names a congressional district. They match no division. In the 2024 General presidential contest these rows hold mail votes only. Include them in a citywide or district total. Leave them out of a map by division.

Special elections cover only the divisions of the seat in question, so they have far fewer divisions than a primary or general.

The number of divisions changes over the years, as the City redraws them. `political_divisions` holds the current divisions only. A join of an older election to it misses the divisions that no longer exist.

No two rows share the same election, division, contest, candidate and party.

## Example queries

Votes for each presidential candidate in each general election, through S3:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT election_name, candidate_name, candidate_party, sum(total_votes) AS votes
FROM read_parquet('s3://opendataphilly/odp-portolan/elections_politics/election_results/year=*/election_results.parquet', hive_partitioning = true)
WHERE contest_name LIKE 'PRESIDENT%' AND election_name LIKE '%General'
GROUP BY ALL ORDER BY election_name, votes DESC;
```

The 2024 General presidential result of each division, with its polygon, for a map:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.division_num, d.geometry,
       sum(r.total_votes) FILTER (WHERE r.candidate_party = 'DEM') AS dem,
       sum(r.total_votes) FILTER (WHERE r.candidate_party = 'REP') AS rep,
       sum(r.total_votes) AS all_votes
FROM read_parquet(getvariable('base') || '/elections_politics/election_results/year=2024/election_results.parquet') r
JOIN read_parquet(getvariable('base') || '/boundaries/political_divisions/political_divisions.parquet') d
  ON r.precinct_code = d.division_num
WHERE r.election_name = '2024 General' AND r.contest_name LIKE 'PRESIDENT%'
GROUP BY d.division_num, d.geometry;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `election_results-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/election-results/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
