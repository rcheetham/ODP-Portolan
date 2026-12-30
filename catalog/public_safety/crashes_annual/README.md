# Philadelphia Traffic Crashes - Annual

The reportable traffic crashes in Philadelphia, one file per year since 2006, from the Pennsylvania Department of Transportation (PennDOT). OpenDataPhilly joined PennDOT's table of crashes to its table of flags. Each row is one crash, with its time, place, conditions, vehicles, people and injuries. Crashes on interstate highways are included.

Source: [Philadelphia Traffic Crashes - Annual](https://opendataphilly.org/datasets/philadelphia-crashes-annual/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Transportation.

## Versions

- `year=<YYYY>/crashes_annual.parquet` holds one calendar year.
- The refresh reads a calendar year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each calendar year. The [source page](https://opendataphilly.org/datasets/philadelphia-crashes-annual/) links them. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles. It makes each point from `DEC_LONGITUDE` and `DEC_LATITUDE`. A crash without coordinates, or with coordinates far outside the city, stays in the file without a point. OpenDataPhilly's GeoJSON files use the same limits and leave those crashes out. The refresh writes the number codes as numbers, because the source writes the same code as `3` in one year and `03` in another.

## License

OpenDataPhilly publishes these files. The data is from the Pennsylvania Department of Transportation (PennDOT), under the [Pennsylvania Data Policy](https://data.pa.gov/data-policy).

## Citation

OpenDataPhilly. Philadelphia Traffic Crashes - Annual. Data from the Pennsylvania Department of Transportation (PennDOT). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-crashes-annual/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
