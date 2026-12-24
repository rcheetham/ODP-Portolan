# SEPTA Detail of Expenses by Company

SEPTA expenses by major category for each operating company, used to observe major trends. Amounts are in thousands of dollars.

Source: [SEPTA Detail of Expenses by Company](https://opendataphilly.org/datasets/septa-finances/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_expenses_by_company.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeoJSON file at https://opendata.arcgis.com/api/v3/datasets/26f40aaeb8ae41d291878ba726b57fed_0/downloads/data?format=csv&spatialRefId=4326.

## License

SEPTA publishes this data under its [terms](https://www.septa.org/license-agreement/).

## Citation

SEPTA. SEPTA Detail of Expenses by Company. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-finances/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
