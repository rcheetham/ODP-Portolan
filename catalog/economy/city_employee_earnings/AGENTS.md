# AGENTS.md — City Employee Earnings

Guidance for AI agents and LLMs working with this collection.

## Overview

Earnings for all City employees, including elected officials and Court staff, since 2019 up to the most recent quarter. This data does not necessarily represent current salaries of employees and is intended for informational purposes only.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/city_employee_earnings/city_employee_earnings.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `calendar_year`, `quarter` — the period. Each row is one employee in one quarter, from 2019 to the latest quarter. `public_id`, `calendar_year` and `quarter` together are unique.
- `public_id` — the employee, across quarters. The source does not define it. `objectid`, `cartodb_id` — row ids.
- `last_name`, `first_name`, `title`, `job_code` — the employee and the job.
- `department_name`, `department_number` — the department, such as `PPD Police`. The City metadata catalog says the department number is the best field to compare across years, because the names changed.
- `base_salary` — the annual base salary. It is null for non-salaried employees. `salary_type` — `Salaried` or `Non-Salaried`.
- `base_gross_pay_qtd`, `overtime_gross_pay_qtd`, `longevity_gross_pay_qtd`, `post_separation_gross_pay_qtd`, `miscellaneous_gross_pay_qtd` — pay in the quarter, to date. Negative values occur, as corrections.
- `employee_category` — `Civil Service` or `Exempt`. `compulsory_union_code` — a one-letter union code. The City metadata catalog points to the Office of Human Resources for the codes.
- `termination_month`, `termination_year` — set only for employees who left. The years run to 2022 only.
- `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table.

## Data quality & usage notes

The table names people and their pay. The City metadata catalog says the data does not necessarily represent current salaries.

The pay is quarter-to-date, so add the quarters for a year. One row has a `base_gross_pay_qtd` above two hundred million dollars and a `miscellaneous_gross_pay_qtd` of nearly the same negative amount. Check large totals for rows like it.

## Example queries

Pay per department in 2025, all quarters:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT department_name,
       count(DISTINCT public_id) AS employees,
       round(sum(base_gross_pay_qtd)) AS base_pay,
       round(sum(overtime_gross_pay_qtd)) AS overtime_pay
FROM read_parquet(getvariable('base') || '/economy/city_employee_earnings/city_employee_earnings.parquet')
WHERE calendar_year = 2025
GROUP BY 1 ORDER BY 3 DESC;
```

## Versions

`city_employee_earnings.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-employee-earnings/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
