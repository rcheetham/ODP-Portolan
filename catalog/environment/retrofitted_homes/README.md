# Retrofitted Homes

Homes retrofitted under a City program. The OpenDataPhilly record gives no other description.

Source: [Retrofitted Homes](https://opendataphilly.org/datasets/retrofitted-homes/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `retrofitted_homes.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `retrofitted_homes` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Retrofitted Homes. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/retrofitted-homes/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
