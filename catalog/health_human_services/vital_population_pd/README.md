# Philadelphia Vital Statistics - Population Metrics (by planning district)

Population metrics are provided at the census tract, planning district, and citywide levels of geography. You can find related vital statistics tables that contain aggregate metrics on natality (births) and mortality (deaths) of Philadelphia residents as well as social determinants of health metrics at the city and planning district levels of geography. This collection mirrors the `Vital_Population_PD` service of the dataset.

Source: [Philadelphia Vital Statistics - Population Metrics](https://opendataphilly.org/datasets/philadelphia-vital-statistics-population-metrics/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `vital_population_pd.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Vital_Population_PD ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Vital Statistics - Population Metrics (by planning district). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-vital-statistics-population-metrics/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
