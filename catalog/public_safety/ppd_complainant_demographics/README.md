# Complaints Against Police: Complainant Demographics

PPD describes the four Complaints Against Police datasets: "The Complaints Against Police (CAP) dataset documents the civilian complaints alleging police misconduct; the CAP Findings dataset provides demographic details of the police officer involved, the allegations, and the status of the PPD's Internal Affairs Division's investigation of and findings (if available) about the allegation; the Complainant Demographics dataset shows the race, sex, and age of each person who filed a complaint against a police officer by complaint number, and CAP History dataset details the timeline by which PPD released the complaint, concluded the investigation, and determined any resulting discipline." The source "Includes data from the past five years", so older complaints leave the source. The versions of this collection keep them.

Source: [Complaints Against Police: Complainant Demographics](https://opendataphilly.org/datasets/complaints-against-police/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety.

## Versions

- `ppd_complainant_demographics.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `ppd_complainant_demographics` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Complaints Against Police: Complainant Demographics. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/complaints-against-police/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
