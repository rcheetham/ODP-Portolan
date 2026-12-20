# Community Services

A list of humanitarian resources within Philadelphia. Includes homeless shelters, health clinics, food pantries, soup kitchens, women and children shelters, etc.

Source: [Community Services](https://opendataphilly.org/datasets/community-services/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Food.

## Versions

- `community_services.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://raw.githubusercontent.com/CodeForPhilly/RAPper/master/resources.csv.

## License

Code for Philly publishes this data under its [terms](https://opensource.org/license/mit).

## Citation

Code for Philly. Community Services. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/community-services/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
