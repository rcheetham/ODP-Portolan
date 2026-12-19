# PPR Playstreets Locations (street segments)

The streets involved in the PPR Playstreets Program. This program closes designated streets to traffic so that kids have a safe place to play when school is out. This collection mirrors the `ppr_play_streets_centerline` service of the dataset.

Source: [PPR Playstreets Locations](https://opendataphilly.org/datasets/ppr-playstreets-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Parks / Recreation.

## Versions

- `ppr_playstreets_centerline.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the ppr_play_streets_centerline ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PPR Playstreets Locations (street segments). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ppr-playstreets-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
