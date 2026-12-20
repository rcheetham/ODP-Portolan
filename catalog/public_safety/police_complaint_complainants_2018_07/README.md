# Philadelphia Police Complaint Archive: Complainants (July 2018)

Late last year, the City of Philadelphia began posting online certain data about civilian complaints against the Philadelphia Police Department. The City will only make these data available on a five-year rolling basis, however.

Source: [Philadelphia Police Complaint Archive: Complainants](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `police_complaint_complainants_2018_07.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CSV file at https://raw.githubusercontent.com/PhillyDeclaration/Philadelphia-Police-Accountability-Project/master/ppd_complaint_complainants_7-18_corrected.csv.

## License

Philly Declaration publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

Philly Declaration. Philadelphia Police Complaint Archive: Complainants (July 2018). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
