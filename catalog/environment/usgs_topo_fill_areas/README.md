# Topographic Change in Philadelphia: Fill Areas

The U.S. Geological Survey mapped how the land surface of the Frankford and Germantown 7.5-minute quadrangles changed during the last century, for the U.S. Army Corps of Engineers.

Source: [Topographic Change in Philadelphia: Fill Areas](https://opendataphilly.org/datasets/topographic-change-in-philadelphia/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `usgs_topo_fill_areas.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the USGSPhillyTopographic ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

U.S. Geological Survey publishes this data under its [terms](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits).

## Citation

U.S. Geological Survey. Topographic Change in Philadelphia: Fill Areas. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/topographic-change-in-philadelphia/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
