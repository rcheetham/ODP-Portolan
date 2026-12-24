# SEPTA Financial Projections (FY24 to FY29)

High-level revenue, expense, and subsidy budgets and projections for SEPTA, fiscal year 2024 through fiscal year 2029. Amounts are in thousands of dollars.

Source: [SEPTA Financial Projections](https://opendataphilly.org/datasets/septa-finances/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_financial_projections.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeoJSON file at https://opendata.arcgis.com/api/v3/datasets/e4e076a358dd4b03a240dafa8d9ccfa5_0/downloads/data?format=csv&spatialRefId=4326.

## License

SEPTA publishes this data under its [terms](https://www.septa.org/license-agreement/).

## Citation

SEPTA. SEPTA Financial Projections (FY24 to FY29). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-finances/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
