# SEPTA GTFS (bus, trolley and Metro)

SEPTA schedule and location information in GTFS format for bus, trolley and subway service. This is the bus feed of SEPTA's current production GTFS release.

Source: [SEPTA GTFS](https://opendataphilly.org/datasets/septa-gtfs/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `<table>.parquet` holds each file of the current release, and `septa_gtfs_bus.zip` is the feed zip as published. `collection.json` names the release in `version`.
- A new release replaces every table at once. The tables and the zip of each earlier release stay together at `versions/<version>/` and never change.

`collection.json` lists the columns of each table in the `table:columns` of its asset. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GTFS feed at https://www3.septa.org/developer/gtfs_public.zip, inner zip `google_bus.zip`. It writes each file of the feed to Parquet with every column and row. `stops` and `shapes` become GeoParquet points in longitude and latitude (CRS84), sorted along a Hilbert curve. Fields that the GTFS reference types as numbers become numbers when every value parses. Every other field stays text, so IDs keep their leading zeros. The vector tiles draw one line per `shape_id`.

## License

SEPTA publishes this data under its [terms](https://www.septa.org/license-agreement/).

## Citation

SEPTA. SEPTA GTFS (bus, trolley and Metro). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-gtfs/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
