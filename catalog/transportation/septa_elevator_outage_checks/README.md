# SEPTA Elevator Outage History: Logging Check-ins

The daily check-ins of the logger that records SEPTA elevator outages. Each row is one check, with the number of elevators that SEPTA's feed listed as out. It shows the gaps in the log. This is an independent record, not an official SEPTA dataset.

Source: [SEPTA Elevator Outage History: Logging Check-ins](https://opendataphilly.org/datasets/septa-elevator-outage-history/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_elevator_outage_checks.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://raw.githubusercontent.com/meyeringn/philly-civic-data/main/data/septa-elevator/coverage.csv.

## License

OpenDataPhilly says: "Compiled from SEPTA's public feed, so SEPTA's license terms apply. Please credit Nico Meyering for the outage history."

## Citation

Nico Meyering. SEPTA elevator outage log from UpLift. https://github.com/meyeringn/uplift-transit. Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
