# Topographic Contours - 1 ft

Lines of equal ground elevation in Philadelphia, 1 foot apart, one file per survey year: 2015, 2022 and 2025. The lines come from LiDAR.

Source: [Topographic Contours - 1 ft](https://opendataphilly.org/datasets/topographic-contours/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `year=<YYYY>/topographic_contours_1ft.parquet` holds one survey year.
- The refresh reads a survey year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each survey year. The [source page](https://opendataphilly.org/datasets/topographic-contours/) links them. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles. It gives every year the same column names. The source calls the elevation `CONTOUR` in 2015.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Topographic Contours - 1 ft. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/topographic-contours/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
