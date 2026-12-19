# AGENTS.md — Campaign Finance: Expenditures

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the expenditures table.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_expenditures/campfin_expenditures.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/). Several columns are "Not currently populated", and they are null on every row.

- `transaction_id` — the transaction. It is unique on every row.
- `transaction_date`, `transaction_amount`, `transaction_description` — the expenditure, as the filer reported it. `transaction_type` — `Expenditures` on every row.
- `filer_id`, `filer_name`, `filer_type` — who spent. `filer_type` is assigned by a City analyst, such as `Candidate Committee`, `Other PAC` or `Union`. `filer_city`, `filer_state`, `filer_zip`, `filer_local_flag`, `filer_local_flag_desc` — where the filer is.
- `filer_candidate_name`, `candidate_office`, `office_level`, `candidate_party`, `candidate_district_num`, `candidate_district_name` — set only for a filer tied to a candidate.
- `payee_name`, `payee_type`, `payee_city`, `payee_state`, `payee_zip`, `payee_zip4`, `payee_local_flag`, `payee_local_flag_desc` — who was paid. `payee_type` is `Not Specified` on about half the rows.
- `report_id`, `filing_form_id`, `report_year`, `report_cycle_code`, `report_cycle_name`, `report_cycle_start_date`, `report_cycle_end_date`, `report_cycle_due_date`, `report_type`, `report_doc_type`, `report_doc_type_detail`, `report_certified_date`, `report_filed_by`, `report_filing_office`, `report_filing_status`, `report_url` — the report that holds the transaction.
- `report_election_date`, `election_type` — the election the report is for.
- `pa_pac_registry_name`, `pa_pac_registry_type` — the match in the state PAC registry, where one was found.
- `likely_unaffiliated`, `termination_report`, `filer_type_review_status`, `est_trans_count`, `transaction_supertype`, `label_total` — fields for the City's dashboard.
- `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table.

## Data quality & usage notes

The data runs from 2019. It is as the filers reported it. A filer can amend a report, and `report_filing_status` is then `Filed Amendment`.

Payment processors such as ActBlue and Stripe are the most common payees. Many of their rows are processing fees.

## Example queries

Spending per filer type and report year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT report_year, filer_type, round(sum(transaction_amount)) AS spent
FROM read_parquet(getvariable('base') || '/elections_politics/campfin_expenditures/campfin_expenditures.parquet')
GROUP BY 1, 2 ORDER BY 1 DESC, 3 DESC;
```

## Versions

`campfin_expenditures.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
