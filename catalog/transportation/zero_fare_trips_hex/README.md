# Zero Fare Trips by Hex Bin

A table displaying the trips taken by Zero Fare participants by r7 hex bin. Hex bin information: Average area: 1126125 sq feet (0.04 sq miles) Average side length: 659 feet Average diameter: 1317 feet.

Source: [Zero Fare Trips by Hex Bin](https://opendataphilly.org/datasets/zero-fare-trips-by-hex/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Transportation.

## Versions

- `zero_fare_trips_hex.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zero_fare_trips ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Zero Fare Trips by Hex Bin. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/zero-fare-trips-by-hex/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
