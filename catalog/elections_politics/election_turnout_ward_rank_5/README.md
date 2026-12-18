# Voter Election Registration and Turnout (top and bottom wards)

The current dataset captures voter registration counts and voter 'turnout', or the percentage of registered voters who voted in each election, since 2015. The data is aggregated at various levels including the political precinct (division), political ward, and city-wide and shows results for different elections (primary, general, special). This collection mirrors the `election_turnout_ward_rank_5` service of the dataset.

Source: [Voter Election Registration and Turnout](https://opendataphilly.org/datasets/voter-turnout/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `election_turnout_ward_rank_5.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the election_turnout_ward_rank_5 ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Voter Election Registration and Turnout (top and bottom wards). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/voter-turnout/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
