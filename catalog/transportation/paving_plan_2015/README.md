# Paving Plan

City of Philadelphia paving plan for 2015 that displays paving project funding, City - Local Funding, City - Federal Funding, and State Funding.

Source: [Paving Plan](https://opendataphilly.org/datasets/paving-plan/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `paving_plan_2015.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PavingPlan2015 ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Paving Plan. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/paving-plan/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
