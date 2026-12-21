# PWD Customer Service Calls

Every call received by the Customer Information Unit for issues like open hydrants, cave ins, and more. Calls are categorized as to the type of issue at hand.

Source: [PWD Customer Service Calls](https://opendataphilly.org/datasets/pwd-customer-service-calls/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_customer_service_calls.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `pwd_customer_service_calls` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PWD Customer Service Calls. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-customer-service-calls/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
