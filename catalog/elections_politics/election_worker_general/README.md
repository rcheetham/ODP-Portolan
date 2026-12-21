# Election Board Who Worked on Election Day

This data reflects which Election Board Officials worked on Election Day and received payment for their services.

Source: [Election Board Who Worked on Election Day](https://opendataphilly.org/datasets/election-board-who-worked-on-election-day/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `election_worker_general.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `election_worker_general` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Election Board Who Worked on Election Day. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/election-board-who-worked-on-election-day/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
