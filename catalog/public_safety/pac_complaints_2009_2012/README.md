# 2009-2012 Police Advisory Commission Complaints

If looking for current information, please use the https://opendataphilly.org/datasets/complaints-against-police/. The datasets below show historical information about Complaints filed with the Police Advisory Commission, when it was in operation, against Philadelphia Police officers.

Source: [2009-2012 Police Advisory Commission Complaints](https://opendataphilly.org/datasets/2009-2012-police-advisory-commission-complaints/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `pac_complaints_2009_2012.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PAC_Complaints_2009_2012 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. 2009-2012 Police Advisory Commission Complaints. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/2009-2012-police-advisory-commission-complaints/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
