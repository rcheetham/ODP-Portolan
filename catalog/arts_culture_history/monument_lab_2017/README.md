# Speculative Monuments for Philadelphia: 2017 Citywide Exhibition

This data describes proposals for future monuments collected from Philadelphia residents and visitors to during Monument Lab events in May 2015 and Autumn 2017. Each proposal was transcribed and analyzed by the Monument Lab team, and is identified with the location of the proposed monument.

Source: [Speculative Monuments for Philadelphia: 2017 Citywide Exhibition](https://opendataphilly.org/datasets/speculative-monuments-for-philadelphia/) on OpenDataPhilly. OpenDataPhilly lists it under: Arts / Culture / History.

## Versions

- `monument_lab_2017.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeoJSON file at https://raw.githubusercontent.com/MonumentLab/Philadelphia-2017-data/refs/heads/main/monuments.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Monument Lab publishes this data under its [terms](https://opendataphilly.org/datasets/speculative-monuments-for-philadelphia/).

## Citation

Monument Lab. Speculative Monuments for Philadelphia: 2017 Citywide Exhibition. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/speculative-monuments-for-philadelphia/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
