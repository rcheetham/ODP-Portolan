# Riparian Forest Buffers, SE Pennsylvania (2000)

Areas of stream bank sections (including main stem, tributaries and small head water streams) lacking a riparian buffer, or vegetated strip that protects from the impact of adjacent land uses.

Source: [Riparian Forest Buffers, SE Pennsylvania](https://opendataphilly.org/datasets/riparian-buffers/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `riparian_buffers_se_pa_2000.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the HeritageConservancy ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Heritage Conservancy publishes this data under its [terms](https://opendataphilly.org/datasets/riparian-buffers/).

## Citation

Heritage Conservancy. Riparian Forest Buffers, SE Pennsylvania (2000). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/riparian-buffers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
