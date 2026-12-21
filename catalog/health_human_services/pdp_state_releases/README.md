# People Released to Philadelphia from Prison & Jail

This dataset includes people released to Philadelphia from the Philadelphia Department of Prisons (PDP) and the Pennsylvania Department of Correction (PA DOC). Releases from Federal (BOP) incarceration are not included.

Source: [People Released to Philadelphia from Prison & Jail](https://opendataphilly.org/datasets/people-released-to-philadelphia-from-prison-jail/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Public Safety.

## Versions

- `pdp_state_releases.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `pdp_state_releases` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. People Released to Philadelphia from Prison & Jail. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/people-released-to-philadelphia-from-prison-jail/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
