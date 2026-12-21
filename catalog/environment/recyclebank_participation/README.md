# RecycleBank Participation

Please note that the RecyleBank Program no longer exists, therefore this dataset has been archived, and will not be updated, but remains for historical analysis purposes. Dataset shows the count of residents participating in the RecycleBank program by street segment in 2015.

Source: [RecycleBank Participation](https://opendataphilly.org/datasets/recyclebank-participation/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `recyclebank_participation.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `recyclebank_participation` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. RecycleBank Participation. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/recyclebank-participation/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
