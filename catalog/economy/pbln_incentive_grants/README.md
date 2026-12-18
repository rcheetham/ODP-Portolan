# Philadelphia Business Lending Network Incentive Grant Program

Philadelphia Business Lending Network (PBLN) Incentive Grant Program is an initiative to enable undercapitalized business owners to get a loan for business startup, growth, or purchase of commercial property. This program builds on the innovative Philadelphia Business Lending Network to provide additional funds in the form of grants to qualifying low-to-moderate income small businesses who obtain loans through the members of Philadelphia Business Lending Network.

Source: [Philadelphia Business Lending Network Incentive Grant Program](https://opendataphilly.org/datasets/pbln-program-grants/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `pbln_incentive_grants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the philadelphia_business_lending_network_incentive_grant_program ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Business Lending Network Incentive Grant Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pbln-program-grants/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
