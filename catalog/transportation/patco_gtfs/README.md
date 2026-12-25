# PATCO GTFS

The General Transit Feed Specification (GTFS) feed for the PATCO train schedule.

Source: [PATCO GTFS](https://opendataphilly.org/datasets/patco-gtfs/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `<table>.parquet` holds each file of the current release, and `patco_gtfs.zip` is the feed zip as published. `collection.json` names the release in `version`.
- A new release replaces every table at once. The tables and the zip of each earlier release stay together at `versions/<version>/` and never change.

`collection.json` lists the columns of each table in the `table:columns` of its asset. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GTFS feed at https://rapid.nationalrtap.org/GTFSFileManagement/UserUploadFiles/13562/PATCO_GTFS.zip. It writes each file of the feed to Parquet with every column and row. `stops` and `shapes` become GeoParquet points in longitude and latitude (CRS84), sorted along a Hilbert curve. Fields that the GTFS reference types as numbers become numbers when every value parses. Every other field stays text, so IDs keep their leading zeros. The vector tiles draw one line per `shape_id`.

## License

PATCO states no license for this feed. OpenDataPhilly lists it as License Not Specified.

## Citation

Port Authority Transit Corporation (PATCO). PATCO GTFS. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/patco-gtfs/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
