# Catalyst Fund Grants

The Philadelphia Small Business Catalyst Fund is a program aimed at accelerating the growth of small businesses and entrepreneurs through grants, as well as business support and advisory services to ensure long-term success. The data represents businesses that have been awarded the grant thus far.

Source: [Catalyst Fund Grants](https://opendataphilly.org/datasets/catalyst-fund-grants/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy.

## Versions

- `catalyst_fund.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the catalyst_fund ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Catalyst Fund Grants. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/catalyst-fund-grants/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
