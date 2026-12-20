# Philadelphia Land Bank Properties

Projects and properties that the Philadelphia Land Bank has been asked to sell or transfer, followed from the Board agenda to the closing. Build Philly Now compiles the data from Land Bank Board agendas, meeting packages and minutes, City Council resolutions, recorded deeds and Land Bank settlement records, and updates it when new meeting records arrive, usually monthly.

Source: [Philadelphia Land Bank Properties](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/) on OpenDataPhilly. OpenDataPhilly lists it under: Real Estate / Land Records, Planning / Zoning.

## Versions

- `land_bank_properties.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://map.buildphillynow.org/landbankwatch/properties.csv.

## License

Build Philly Now publishes this data under its [terms](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/).

## Citation

Build Philly Now. Philadelphia Land Bank Properties. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
