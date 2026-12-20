# Election Results

The City Commissioners publish "Certified election results for both primary and general elections." Each row is one candidate or ballot choice in one contest in one division, from 2013 on.

Source: [Election Results](https://opendataphilly.org/datasets/election-results/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `year=<YYYY>/election_results.parquet` holds the rows whose `election_date` falls in that year. Rows without a `election_date`, or with one more than a month ahead, are in `year=__HIVE_DEFAULT_PARTITION__/`.
- The refresh extracts a year again only when it changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Election_Results ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Election Results. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/election-results/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
