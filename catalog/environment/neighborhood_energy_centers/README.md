# Neighborhood Energy Centers

DHCD supports the Energy Coordinating Agency’s (ECA) Neighborhood Energy Centers, through which residents can complete applications to seek bill payment assistance, learn how to conserve water, gas and electricity, and obtain energy counseling.

Source: [Neighborhood Energy Centers](https://opendataphilly.org/datasets/neighborhood-energy-centers/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services.

## Versions

- `neighborhood_energy_centers.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `neighborhood_energy_centers` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Neighborhood Energy Centers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/neighborhood-energy-centers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
