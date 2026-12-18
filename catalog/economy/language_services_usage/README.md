# Language Services Usage

This dataset tracks usage of the City's language access services through contracts with external vendors for translation and interpretation.

Source: [Language Services Usage](https://opendataphilly.org/datasets/language-services-usage/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Health / Human Services.

## Versions

- `language_services_usage.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Lang_Access_Services ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Language Services Usage. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/language-services-usage/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
