# Philadelphia Vital Statistics - Social Determinants of Health (SDOH) (by planning district)

Social determinants of health metrics at the city and planning district levels of geography. Please refer to the metadata links below for variable definitions and this technical notes document to access detailed technical notes and variable definitions. This collection mirrors the `Vital_Social_Determinants_PD` service of the dataset.

Source: [Philadelphia Vital Statistics - Social Determinants of Health](https://opendataphilly.org/datasets/philadelphia-vital-statistics-social-determinants-of-health-sdoh/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `vital_social_determinants_pd.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Vital_Social_Determinants_PD ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Vital Statistics - Social Determinants of Health (SDOH) (by planning district). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-vital-statistics-social-determinants-of-health-sdoh/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
