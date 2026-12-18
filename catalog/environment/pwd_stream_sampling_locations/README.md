# PWD Stream Sampling Locations

Locations where PWD has conducted surface water quality sampling and other types of stream assessments. Sampling activities may include water quality grab sampling, habitat assessment, and sampling of invertebrates, fish and algae from wadeable streams.

Source: [PWD Stream Sampling Locations](https://opendataphilly.org/datasets/pwd-stream-sampling-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services, Public Safety.

## Versions

- `pwd_stream_sampling_locations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the StreamSamplingLocations ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PWD Stream Sampling Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-stream-sampling-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
