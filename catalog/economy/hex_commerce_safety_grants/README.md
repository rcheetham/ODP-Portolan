# Commerce Safety and Emergency Grants by Hex Bin

A table showing the count and total dollars of Commerce Safety and Emergency Grants by R9 hex bin.

Source: [Commerce Safety and Emergency Grants by Hex Bin](https://opendataphilly.org/datasets/community-safety-grants-hex/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Economy, Health / Human Services.

## Versions

- `hex_commerce_safety_grants.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the hex_commerce_safety_and_emergency_grants ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Commerce Safety and Emergency Grants by Hex Bin. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/community-safety-grants-hex/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
