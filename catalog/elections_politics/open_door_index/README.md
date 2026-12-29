# Open Door Index

Whether Philadelphia City Council and ten city boards and commissions document nine practices that let Disabled residents take part in public meetings. Each row is one practice for one public body, with the finding, its sources and the date of the check. This is an independent project, not an official City dataset.

Source: [Open Door Index](https://opendataphilly.org/datasets/open-door-index/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `open_door_index.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://raw.githubusercontent.com/meyeringn/philly-civic-data/main/data/open-door-index/findings.csv.

## License

The publisher asks for this credit: "Open Door Index by Nico Meyering, https://meyeringn.github.io/open-door-index/ (CC BY 4.0)".

## Citation

Nico Meyering. Open Door Index. https://meyeringn.github.io/open-door-index/ (CC BY 4.0). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
