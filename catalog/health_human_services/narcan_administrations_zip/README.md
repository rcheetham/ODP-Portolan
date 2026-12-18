# Narcan Administrations By ZIP Code

Percent change of Narcan administrations in each zip code by year.

Source: [Narcan Administrations By ZIP Code](https://opendataphilly.org/datasets/narcan-administrations/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Public Safety.

## Versions

- `narcan_administrations_zip.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the stat360_narcan_administrations ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Narcan Administrations By ZIP Code. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/narcan-administrations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
