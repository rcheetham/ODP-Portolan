# Commodities Contracts

Contracts that the City of Philadelphia's Procurement Department bid and awarded for supplies, equipment, non-professional services and public works, for fiscal 2014 to the first quarter of fiscal 2016. Each file has the contracts that were renewed or received payment in one fiscal quarter.

Source: [Commodities Contracts](https://opendataphilly.org/datasets/commodities-contracts/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance.

## Versions

- `year=<YYYY-QN>/commodities_contracts.parquet` holds one fiscal quarter.
- The refresh reads a fiscal quarter again only when its source file changed. The outgoing file of that quarter stays at `versions/<YYYY-QN>/<version>.parquet` and never changes. `collection.json` lists every quarter and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each fiscal quarter. The [source page](https://opendataphilly.org/datasets/commodities-contracts/) links them. It writes the dates as dates and the amounts as numbers, without the dollar signs and commas of the source.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Commodities Contracts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/commodities-contracts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
