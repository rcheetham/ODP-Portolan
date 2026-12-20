# AGENTS.md — Real Estate Transfers

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Records publishes "data for all documents recorded since December 06, 1999, including all real estate transfers in Philadelphia. Document type, grantor, and grantee information is presented by address for each transaction."

## Accessing the data

The rows are split into one GeoParquet file per year of `recording_date`, at
`year=<YYYY>/real_estate_transfers.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2025/real_estate_transfers.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/real_estate_transfers/year=*/real_estate_transfers.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `recording_date`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `recording_date` — when the Department of Records recorded the document. It sets the year file.
- `document_date`, `display_date`, `receipt_date` — other dates of the document. `display_date` can be decades before `recording_date`.
- `document_id` — the recorded document. One document can cover several properties, with one row each, so a value repeats. `property_count` gives the number of properties. `record_id` is unique per row.
- `document_type` — such as `DEED`, `MORTGAGE` or `SATISFACTION OF MORTGAGE`. Most rows are not sales.
- `grantors`, `grantees` — the parties, as recorded.
- `cash_consideration`, `other_consideration`, `total_consideration` — the price. Zero is common, and so is a nominal `1`. The `adjusted_` columns divide a multi-property price.
- `assessed_value`, `fair_market_value`, `common_level_ratio`, `state_tax_amount`, `state_tax_percent`, `local_tax_amount`, `local_tax_percent` — transfer tax facts. They are null on most rows that are not deeds.
- `street_address`, `address_low`, `address_high`, `street_predir`, `street_name`, `street_suffix`, `unit_num`, `condo_name` — the address in parts. `zip_code` has nine digits.
- `opa_account_num` — the OPA account. It joins to `parcel_number` in `opa_properties_public`. `reg_map_id`, `matched_regmap` — the registry map parcel.
- `ward` — text. `discrepancy` — `True` or `False`, null on many rows. `legal_remarks` — free text.
- `receipt_num`, `gdb_geomattr_data` — null on every 2025 row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A year file holds one calendar year in UTC, not in Philadelphia time. So the 2025 file starts with rows from the evening of 31 December 2024, local time. Filter on the timestamp column itself when the local day matters.

The `year=1999` file holds every document recorded in 1999 or earlier, back to 1974. The City publishes the documents recorded since December 1999, so the earlier rows are a small part of what was recorded. Filter on `recording_date` to separate the years. A few rows have no `recording_date`, and they are in the
no-date file. Rows without a matched address have no geometry.

For 2025, nearly every row with an `opa_account_num` matches a `parcel_number` in
`opa_properties_public`.

## Example queries

Deeds and the median price per year, from 2015, through S3:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS deeds, median(total_consideration) AS median_price
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/real_estate_transfers/year=*/real_estate_transfers.parquet', hive_partitioning = true)
WHERE year >= 2015 AND document_type = 'DEED' AND total_consideration > 1
GROUP BY 1 ORDER BY 1;
```

2025 deeds with the property's OPA facts:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT t.recording_date, t.street_address, t.total_consideration, o.category_code_description, o.market_value
FROM read_parquet(getvariable('base') || '/economy/real_estate_transfers/year=2025/real_estate_transfers.parquet') t
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
  ON o.parcel_number = t.opa_account_num
WHERE t.document_type = 'DEED'
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `real_estate_transfers-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is daily ([source](https://opendataphilly.org/datasets/real-estate-transfers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
