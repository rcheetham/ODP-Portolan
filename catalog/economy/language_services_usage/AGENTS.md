# AGENTS.md — Language Services Usage

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset tracks usage of the City's language access services through contracts with external vendors for translation and interpretation.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/language_services_usage/language_services_usage.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one interpretation or translation transaction. The table has no geometry.

- `service_date` — when the service took place.
- `fiscal_year`, `quarter` — text such as `FY26` and `Q1`. `calendar_year` is text too.
- `vendor` — the language services vendor: `ULG`, `GLOBO`, `LSA`, `Powerling` or `NSC`.
- `service_type` — `Interpretation` or `Translation`. `service_detail` adds the mode, such as `Telephonic Consecutive`.
- `dept_number`, `agency_code`, `agency_name__from_code` — the City department. `agency_code` starts with the department number on almost all rows.
- `language` — the language in the City's names. `vendor_language` is the vendor's spelling, with more variants. `lang_group` and `lang_family` group the languages.
- `transactions_count` — 1 on almost all rows.
- `description` — the call length, such as `5 minutes`, or a fee note. Mostly null.
- `total_charged` — the charge in dollars, on about a third of rows.
- `transaction_id`, `client_name` — vendor identifiers. Null on some rows.

## Data quality & usage notes

- Group by `language` or `lang_group`, not `vendor_language`.
- `total_charged` is null for every `NSC` row and for most rows of the other vendors. A sum of `total_charged` is not the City's spend.
- Telephone interpretation is most of the table. The health department is the largest user.

## Example queries

The top languages in the newest fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT language, count(*) AS transactions
FROM read_parquet(getvariable('base') || '/economy/language_services_usage/language_services_usage.parquet')
WHERE fiscal_year = (SELECT max(fiscal_year)
  FROM read_parquet(getvariable('base') || '/economy/language_services_usage/language_services_usage.parquet'))
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`language_services_usage.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/language-services-usage/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
