# 311 Service and Information Requests

Philly311 publishes "all service and information requests since December 8th, 2014 submitted to Philly311 via the 311 mobile application, calls, walk-ins, emails, the 311 website or social media."

Source: [311 Service and Information Requests](https://opendataphilly.org/datasets/311-service-and-information-requests/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services, Transportation.

## Versions

- `year=<YYYY>/service_requests_311.parquet` holds the rows whose `requested_datetime` falls in that year. Rows without a `requested_datetime`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.
- The vector tiles show the newest year only.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `public_cases_fc` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. 311 Service and Information Requests. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/311-service-and-information-requests/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
