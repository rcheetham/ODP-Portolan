# PPR Adult Exercise Equipment

Displays the locations of adult exercise equipment located within or are maintained by Philadelphia Parks and Recreation (PPR).

Source: [PPR Adult Exercise Equipment](https://opendataphilly.org/datasets/ppr-adult-exercise-equipment/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services, Parks / Recreation.

## Versions

- `ppr_adult_exercise_equipment.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `ppr_adult_exercise_equipment` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PPR Adult Exercise Equipment. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ppr-adult-exercise-equipment/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
