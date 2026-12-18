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
on `year` reads only the files of that year. Rows without a `election_date`
have a null `year`.

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `election_results-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/election-results/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
