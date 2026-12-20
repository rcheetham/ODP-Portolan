# Pennypack Park Trail Map

This is a map of trails in Pennypack Park, Lorimer Park and Pennypack Trust located in Northeast Philadelphia and Montgomery County, PA. Trails were identified and collected using common GPS watches (Garmin, Polar, etc) GPX data and verifying trails visually using high res aerial imagery to accurately adjust to trails.

Source: [Pennypack Park Trail Map](https://opendataphilly.org/datasets/pennypack-park-trail-map/) on OpenDataPhilly. OpenDataPhilly lists it under: Parks / Recreation, Environment.

## Versions

- `pennypack_park_trails.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeoJSON file at https://raw.githubusercontent.com/opendataphilly/odp-data-storage/master/pennypack-trails/pennypack-trails.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

OpenDataPhilly volunteer publishes this data under its [terms](https://opendataphilly.org/datasets/pennypack-park-trail-map/).

## Citation

OpenDataPhilly volunteer. Pennypack Park Trail Map. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pennypack-park-trail-map/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
