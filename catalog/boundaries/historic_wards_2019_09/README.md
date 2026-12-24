# Historic Political Wards (September 2019)

Philadelphia political wards as drawn in September 2019. Wards and ward divisions change over time. Map an election with the boundaries in effect on its date. OpenDataPhilly collected these editions from PASDA, Azavea, Robert Cheetham's archives, and open records requests to the City, and made their attribute tables match across years.

Source: [Historic Political Wards](https://opendataphilly.org/datasets/historic-political-wards-divisions/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics, Boundaries.

## Versions

- `historic_wards_2019_09.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://raw.githubusercontent.com/opendataphilly/odp-data-storage/refs/heads/master/philadelphia-wards-divisions/2019-09/2019-09-wards.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

OpenDataPhilly publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

OpenDataPhilly. Historic Political Wards (September 2019). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/historic-political-wards-divisions/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
