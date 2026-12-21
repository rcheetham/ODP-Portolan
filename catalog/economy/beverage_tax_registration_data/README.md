# Philadelphia Beverage Tax Registered Distributors and Dealers

Businesses that registered as sweetened beverage distributors or dealers that file and pay the tax. It shows only those who consented to share their information publicly. The source says the data stopped receiving updates.

Source: [Philadelphia Beverage Tax Registered Distributors and Dealers](https://opendataphilly.org/datasets/philadelphia-beverage-tax-registered-distributors-and-dealers/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy, Food, Health / Human Services.

## Versions

- `beverage_tax_registration_data.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `beverage_tax_registration_data` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Beverage Tax Registered Distributors and Dealers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-beverage-tax-registered-distributors-and-dealers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
