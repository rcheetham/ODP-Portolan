# OPA Properties

Property characteristics and assessments "from the Office of Property Assessment for all properties in Philadelphia". OPA notes that some values "may not yet reflect the data used to calculate the most recent tax year's property value."

Source: [OPA Properties](https://opendataphilly.org/datasets/philadelphia-properties-and-assessment-history/) on OpenDataPhilly. OpenDataPhilly lists it under: Real Estate / Land Records.

## Versions

- `opa_properties_public.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `opa_properties_public` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. OPA Properties. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-properties-and-assessment-history/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
