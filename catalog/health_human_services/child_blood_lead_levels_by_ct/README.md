# Philadelphia Child Blood Lead Levels (by Census Tract)

This dataset includes the number of newly identified (incident) children with blood lead levels (BLL) ≥5 µg/dL, the number of children screened, and the percent of children screened with BLLs ≥5 µg/dL. The ZIP code data is for 2015 and the census tract data is for 2013-2015. This collection mirrors the `child_blood_lead_levels_by_ct` table of the dataset.

Source: [Philadelphia Child Blood Lead Levels](https://opendataphilly.org/datasets/philadelphia-child-blood-lead-levels/) on OpenDataPhilly. OpenDataPhilly lists it under: Education, Health / Human Services, Public Safety.

## Versions

- `child_blood_lead_levels_by_ct.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `child_blood_lead_levels_by_ct` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Child Blood Lead Levels (by Census Tract). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-child-blood-lead-levels/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
