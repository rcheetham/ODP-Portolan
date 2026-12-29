# SEPTA Elevator Outage History

A history of the elevator outages in SEPTA's public elevator outage feed, which keeps no history of its own. Each row is one outage, with the line, station, elevator, SEPTA's message to riders, and the first and last checks that saw it. This is an independent record, not an official SEPTA dataset.

Source: [SEPTA Elevator Outage History](https://opendataphilly.org/datasets/septa-elevator-outage-history/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_elevator_outage_history.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://raw.githubusercontent.com/meyeringn/philly-civic-data/main/data/septa-elevator/outages.csv.

## License

OpenDataPhilly says: "Compiled from SEPTA's public feed, so SEPTA's license terms apply. Please credit Nico Meyering for the outage history."

## Citation

Nico Meyering. SEPTA elevator outage log from UpLift, recorded from SEPTA's public elevator outage feed. https://github.com/meyeringn/uplift-transit. Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
