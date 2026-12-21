# Street Centerlines for Vision Zero High Injury Network 2017

This dataset contains a modified version of street centerlines used for spatial analysis to derive the High Injury Network (HIN). This version has been arrived at, using steps described in the methodology for High Injury Network.

Source: [Street Centerlines for Vision Zero High Injury Network 2017](https://opendataphilly.org/datasets/street-centerlines-for-vision-zero-high-injury-network-2017/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation.

## Versions

- `streetcenterline_hin.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `streetcenterline_hin` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Street Centerlines for Vision Zero High Injury Network 2017. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/street-centerlines-for-vision-zero-high-injury-network-2017/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
