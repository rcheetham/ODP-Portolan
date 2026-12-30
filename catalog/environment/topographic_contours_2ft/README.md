# Topographic Contours - 2 ft

Lines of equal ground elevation in Philadelphia, 2 feet apart, one file per survey year: 2004, 2015 and 2018. The 2004 lines come from aerial photographs, and the 2015 and 2018 lines come from LiDAR. Most of the lines inside the city in the 2004 file date from 1996.

Source: [Topographic Contours - 2 ft](https://opendataphilly.org/datasets/topographic-contours/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `year=<YYYY>/topographic_contours_2ft.parquet` holds one survey year.
- The refresh reads a survey year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each survey year. The [source page](https://opendataphilly.org/datasets/topographic-contours/) links them. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles. It gives every year the same column names. The source calls the elevation `ELEV` in 2004 and `CONTOUR` in 2015. It takes the 2015 lines from the City's 1-foot file and keeps those with an even elevation, because the 2015 2-foot shapefile is cut off.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Topographic Contours - 2 ft. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/topographic-contours/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
