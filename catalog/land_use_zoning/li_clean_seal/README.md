# Licenses and Inspections Clean and Seal

Address, date of abatement, and more for properties that have been cleaned and sealed by the L&I Clean & Seal Unit.

Source: [Licenses and Inspections Clean and Seal](https://opendataphilly.org/datasets/licenses-and-inspections-clean-and-seal/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records.

## Versions

- `li_clean_seal.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `clean_seal` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Clean and Seal. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-clean-and-seal/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
