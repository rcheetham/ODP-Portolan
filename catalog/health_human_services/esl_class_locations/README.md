# Philadelphia ESL (English as a Second Language) Class Locations

Location of English as a Second Language (ESL) classes in Philadelphia. To find the best site to visit for ESL classes, or to enroll in training for volunteers to become an ESL tutor, please contact the Office of Adult Education at 215-686-5250.

Source: [Philadelphia ESL](https://opendataphilly.org/datasets/philadelphia-esl-english-as-a-second-language-class-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Education.

## Versions

- `esl_class_locations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `esl_class_locations` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia ESL (English as a Second Language) Class Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-esl-english-as-a-second-language-class-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
