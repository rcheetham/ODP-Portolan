# Certified for Rental Suitability

Properties that have applied and been approved as suitable for renting.

Source: [Certified for Rental Suitability](https://opendataphilly.org/datasets/certified-for-rental-suitability/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `li_rental_suitability.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CERT_RENTAL_SUTBLTY ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Certified for Rental Suitability. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/certified-for-rental-suitability/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
