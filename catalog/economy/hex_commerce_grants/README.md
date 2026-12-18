# Commerce Grants by Hex Bin

Count of Commerce grants aggregated using H3 resolution 9 hex bins for visualization for Philly Stat 360. Commerce grants include: -Philadelphia Business Lending Network Incentive Grant Program -Catalyst Fund -Quality Jobs Program -Fair Chance Hiring Initiative -Neighborhood Funding Stream Program Hex bin information: Average area: 1126125 sq feet (0.04 sq miles) Average side length: 659 feet Average diameter: 1317 feet.

Source: [Commerce Grants by Hex Bin](https://opendataphilly.org/datasets/commerce-grants-by-hex-bin/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy.

## Versions

- `hex_commerce_grants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_commerce_grants ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Commerce Grants by Hex Bin. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/commerce-grants-by-hex-bin/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
