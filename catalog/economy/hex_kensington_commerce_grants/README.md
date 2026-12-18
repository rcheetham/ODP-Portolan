# Kensington Commerce Grants by Hex Bin

The dollar amount and count of three types of Commerce grants aggregated by resolution 9 hex bins in Kensington area, including storefront grants, business growth grants, and safety and emergency grants. The dataset is used for the 'Economic Opportunities' tab on the Kensington Dashboard.

Source: [Kensington Commerce Grants by Hex Bin](https://opendataphilly.org/datasets/kensington-commerce-grants-by-hex/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Public Safety, Economy.

## Versions

- `hex_kensington_commerce_grants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the economic_opportunity_kensington_map ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Kensington Commerce Grants by Hex Bin. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/kensington-commerce-grants-by-hex/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
