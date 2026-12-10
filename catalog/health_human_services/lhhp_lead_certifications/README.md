# Lead Paint Certifications

The current lead certification status of each property in the city by OPA account number, from the Lead and Healthy Homes Program. Owners of property built before 1978 must certify it lead free or lead safe before they rent it. A table without geometry.

Source: [Lead Paint Certifications](https://opendataphilly.org/datasets/lead-paint-certs/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Environment.

## Versions

- `lhhp_lead_certifications.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the lhhp_lead_certifications ArcGIS table.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Lead Paint Certifications. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/lead-paint-certs/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
