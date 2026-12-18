# CREAL Loan Program

Commercial Real Estate Acquisition Loan Program (CREAL) is a City of Philadelphia program administered through a CDFI, currently the Women's Opportunities Resource Center (WORC). This program is designed to assist undercapitalized business owners in securing loans to purchase commercial spaces for their operations.

Source: [CREAL Loan Program](https://opendataphilly.org/datasets/creal-program/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `creal_loans.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the commercial_real_estate_acquisition_loan_program ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. CREAL Loan Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/creal-program/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
