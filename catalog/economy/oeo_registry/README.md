# OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises

A database of all Minority/Women/Disable Owned (MWD) owned businesses that are registered with the City of Philadelphia's Office of Economic Opportunity (OEO).

Source: [OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises](https://opendataphilly.org/datasets/oeo-registry-of-certified-minoritywomendisable-owned-business-enterprises/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy.

## Versions

- `oeo_registry.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `oeo_registry` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/oeo-registry-of-certified-minoritywomendisable-owned-business-enterprises/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
