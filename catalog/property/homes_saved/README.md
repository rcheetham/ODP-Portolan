# Homes Saved

To prevent homeowners from becoming homeless due to foreclosure, the City initiated the Residential Mortgage Foreclosure Prevention Program, an innovative program that links a Court of Common Pleas order requiring that homeowners facing foreclosure have an opportunity to meet with their lenders to negotiate an alternative to foreclosure with City-funded housing counseling, outreach, a hotline and legal assistance. Working together, the City and the Court have created and implemented a national model.

Source: [Homes Saved](https://opendataphilly.org/datasets/homes-saved/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy, Health / Human Services, Real Estate / Land Records.

## Versions

- `homes_saved.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `homes_saved` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Homes Saved. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/homes-saved/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
