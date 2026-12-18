# AGENTS.md — Philadelphia Household Internet Assessment Survey

Guidance for AI agents and LLMs working with this collection.

## Overview

A survey assessment on home broadband and device access in the City of Philadelphia.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/household_internet_survey_2021/household_internet_survey_2021.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one survey respondent. The table has no geometry.

- `RESP_ID` — the respondent. It is unique.
- `INTERVIEW_DATE` — text in the form `29-Jun-21`. All interviews are from June and July 2021.
- `ZIP_CODE` — the respondent's ZIP Code as an integer.
- `RESP_*` columns — the respondent's age, gender, race, ethnicity, education and awareness of City programs.
- `HH_*` columns — the household's income, size, devices, internet service and reasons for no broadband.
- `STATISTICAL_WEIGHT` — the survey weight. The weights sum to the number of respondents.
- `RESP_RACE_OTHER_RACE_DETAIL`, `HH_NO_DISCOUNT_INTERNET_OTHER` — free text answers.

## Data quality & usage notes

- The answers are numeric codes. This catalog does not hold the codebook. Get it from the source page before you label a code.
- Some code columns are text because they hold `#NULL!`, the SPSS empty value, for questions the respondent did not get. Treat `#NULL!` as null.
- `ZIP_CODE` holds some values outside Philadelphia and some placeholders, such as `99998` and `99999`.
- Use `STATISTICAL_WEIGHT` for any citywide share. An unweighted count describes the sample only.

## Example queries

The weighted share of households for each `HH_ANY_INTERNET_ACCESS` code:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT HH_ANY_INTERNET_ACCESS, round(sum(STATISTICAL_WEIGHT) / (SELECT sum(STATISTICAL_WEIGHT)
         FROM read_parquet(getvariable('base') || '/economy/household_internet_survey_2021/household_internet_survey_2021.parquet')), 3) AS share
FROM read_parquet(getvariable('base') || '/economy/household_internet_survey_2021/household_internet_survey_2021.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`household_internet_survey_2021.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-household-internet-assessment-survey/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
