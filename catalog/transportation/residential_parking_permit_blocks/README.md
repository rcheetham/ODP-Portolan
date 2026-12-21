# Residential Parking Permit Blocks

Blocks in the Philadelphia Parking Authority's residential permit parking districts. The OpenDataPhilly record gives no other description.

Source: [Residential Parking Permit Blocks](https://opendataphilly.org/datasets/residential-parking-permit-blocks/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `residential_parking_permit_blocks.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `residential_parking_permit_blocks` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Residential Parking Permit Blocks. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/residential-parking-permit-blocks/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
