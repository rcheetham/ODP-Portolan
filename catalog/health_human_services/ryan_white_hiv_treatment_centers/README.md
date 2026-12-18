# Ryan White HIV Treatment Centers

Street location, contact information and hours of PDPH-funded HIV Treatment Centers.

Source: [Ryan White HIV Treatment Centers](https://opendataphilly.org/datasets/ryan-white-hiv-treatment-centers/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `ryan_white_hiv_treatment_centers.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the RW_HIV_Treatment_Centers ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Ryan White HIV Treatment Centers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ryan-white-hiv-treatment-centers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
