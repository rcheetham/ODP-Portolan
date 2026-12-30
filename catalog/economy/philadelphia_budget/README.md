# Philadelphia Budget Data

The City of Philadelphia's budget by fund, department and class, one file per fiscal year since fiscal 2016. A volunteer extracted it from the PDF files of the City's budget in brief. The column `stage` separates the proposed, adopted, estimated and actual amounts.

Source: [Philadelphia Budget Data](https://opendataphilly.org/datasets/acouch-philadelphia-budget-data/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance.

## Versions

- `year=<YYYY>/philadelphia_budget.parquet` holds one fiscal year.
- The refresh reads a fiscal year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.parquet` and never changes. `collection.json` lists every year and every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the file that the publisher posts for each fiscal year. The [source page](https://opendataphilly.org/datasets/acouch-philadelphia-budget-data/) links them. The publisher has one file for each stage of a fiscal year. The refresh puts them in one file and adds the column `stage`. It leaves out the pivot files, which arrange the same amounts another way.

## License

OpenDataPhilly lists the license of this data as not specified. The [source repository](https://github.com/acouch/phila-budget-site) states none.

## Citation

Aaron Couch. Philadelphia Budget Data. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/acouch-philadelphia-budget-data/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
