# Economic Opportunity Plans (Aviation, Public Property, Streets and Water)

Economic Opportunity Plans (EOP) of City contracts and projects. The OpenDataPhilly record gives no other description. This collection mirrors the `eop_avi_nonpubworks_pubprop_streets_water` table of the dataset.

Source: [Economic Opportunity Plans](https://opendataphilly.org/datasets/economic-opportunity-plans/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy.

## Versions

- `eop_avi_nonpubworks_pubprop_streets_water.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `eop_avi_nonpubworks_pubprop_streets_water` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Economic Opportunity Plans (Aviation, Public Property, Streets and Water). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/economic-opportunity-plans/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
