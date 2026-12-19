# Big Belly Trash Bin Usage

Readings from the City's Big Belly trash bins. Each row has a bin serial number, a stream type, a timestamp and a fill level. The source page does not describe the data.

Source: [Big Belly Trash Bin Usage](https://opendataphilly.org/datasets/big-belly-trash-bin-usage/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `big_belly_trash_bin_usage.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `big_belly_trash_bin_usage` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Big Belly Trash Bin Usage. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/big-belly-trash-bin-usage/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
