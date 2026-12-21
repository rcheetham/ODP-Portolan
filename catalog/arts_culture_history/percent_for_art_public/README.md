# Percent for Art Locations

Locations and basic information on public art that is part of the Percent for Art program. Updated as needed.

Source: [Percent for Art Locations](https://opendataphilly.org/datasets/percent-for-art-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Arts / Culture / History, Economy, Health / Human Services, Planning / Zoning.

## Versions

- `percent_for_art_public.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `percent_for_art_public` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Percent for Art Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/percent-for-art-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
