# Overdose deaths and outreach by ZIP code

Overdose deaths and Opioid Response Unit canvasing by ZIP code. ZIP codes with 0 overdose deaths represent a value of less than 10 but are suppressed for privacy reasons.

Source: [Overdose deaths and outreach by ZIP code](https://opendataphilly.org/datasets/phillystat360-overdose-deaths-by-zip/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Public Safety.

## Versions

- `overdose_outreach_zip.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the overdose_deaths_oru_canvassing_zipcode ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Overdose deaths and outreach by ZIP code. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/phillystat360-overdose-deaths-by-zip/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
