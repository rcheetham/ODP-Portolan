# Scheduled refresh

`.github/workflows/refresh.yml` keeps the catalog current with its sources.
`tools/arcgis.py` probes three kinds of source, set by `source` in
`tools/sources.json`:

| `source` | Probe | Extract |
|---|---|---|
| none (ArcGIS) | `editingInfo` and `returnCountOnly` | `portolan extract arcgis` |
| `carto` | `count(*)` and the newest `edit_col` | `gpio extract carto` |
| `file` | the `Last-Modified` header. A file has no row count | a download, then `gpio convert geoparquet` for a layer, or DuckDB for a table |

A `file` entry reads what the extension of its URL names:

- `.geojson`: a layer.
- `.zip`: a layer from the one shapefile in the ZIP. `member` names the
  shapefile when the ZIP holds several. `crs` gives the CRS when the ZIP has
  no `.prj`, such as `"EPSG:2272"`.
- `.csv` or `.xlsx`: a table with `"kind": "table"`. DuckDB sets each column
  type from every row, so a column that turns from digits to text late in the
  file stays text. `sheet` names the sheet of a workbook when it is not the
  first.

A host that sends no `Last-Modified`, such as raw.githubusercontent.com,
makes the file due every `min_days`. The row hash then decides whether a new
version is published.

PASDA puts the release month in each file name. A `file` entry with
`jkan_match` takes the newest matching link in its OpenDataPhilly record, so
the refresh follows a new release. Each change at the source becomes a new
version. Every earlier version stays readable, and the bucket holds one copy
of each.

## Layout

Each collection has one current file and one file per earlier version:

| Path | Content | Changes |
|---|---|---|
| `<topic>/<coll>/<coll>.parquet` | The current version | Every new version |
| `<topic>/<coll>/<coll>.pmtiles` | Tiles for the current version | Every new version |
| `<topic>/<coll>/versions/<version>.parquet` | An earlier version | Never |
| `<topic>/<coll>/collection.json` | Every version: dates, row count, checksum | Every new version |

The version label is the UTC date of the extract. A forced second run on one
day gets `<date>-2`. `<topic>` is the subcatalog that holds the collection,
such as `property`. `stac_versions.rel` finds it from the `catalog/` tree.

Read the current data at the fixed URL:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';
SELECT count(*) FROM read_parquet(getvariable('base') || '/property/dor_parcel/dor_parcel.parquet');
```

Read an earlier version at `<topic>/<coll>/versions/<version>.parquet`. In
`collection.json`, the asset named after the collection is the current
version, and each `version-<version>` asset (role `archive`) is an earlier
one.

### Yearly collections

A Carto table too large to extract in one request has `"mode": "yearly"`
and a `date_col` in `tools/sources.json`. It has one file per year of
`date_col`, as Hive partitions, per the partitioned collection rules of the
Portolan formats spec:

| Path | Content | Changes |
|---|---|---|
| `<topic>/<coll>/year=<YYYY>/<coll>.parquet` | The rows of one year | When that year changes |
| `<topic>/<coll>/year=__HIVE_DEFAULT_PARTITION__/<coll>.parquet` | Rows with no `date_col` | When those rows change |
| `<topic>/<coll>/<coll>.pmtiles` | Tiles for the newest year only | When the newest year changes |
| `<topic>/<coll>/versions/<YYYY>/<version>.parquet` | An earlier file of one year | Never |

- The probe sends one `GROUP BY` query and gets the row count of each year,
  and the newest `edit_col` value of each year when the entry has one.
- A year is due when it is new, when its row count changed, or when its
  newest edit is later than the version holds. Without an `edit_col`, the
  newest two years are due every `min_days`, and the row hash decides.
- An older year without an `edit_col` reopens only when its count changes.
- Each year is extracted with `gpio extract carto --where`. The columns are
  then cast to the Postgres types that Carto reports, so every year has the
  same schema. The refresh stops a collection whose new year has different
  columns from the others.
- In `collection.json`, each year is an asset named `<coll>-<YYYY>`, and each
  earlier file of a year is an asset named `version-<YYYY>-<version>`. The
  Collection carries `partition:glob` and a `custom-s3` storage scheme for
  the Source Cooperative endpoint.
- A year that the source no longer holds stops the collection. A person
  decides what the archive does with it.
- To remove such a year, list it in the entry's `retire_years`. The refresh
  then archives the year's file under `versions/<YYYY>/` and removes the
  year's asset. It writes the current key and the archive key to
  `deletions.txt` in the staged folder. `tools/upload_data.py` deletes the
  current file only after it finds the archive in the bucket.

A table that its publisher posts as one file per school year has
`"source": "file"` with `"mode": "yearly"`. `files` in the entry names the file
of each year, and the folder is `year=<YYYY-YYYY>`. `columns` lists the
columns and types that every year has:

- `rename` maps an earlier column name to its current name.
- `lacks` names the columns that one file does not have. They are null.
- `set` corrects a column whose value the file states wrong.
- `null` names the mark that one file writes for no value, such as `.`.
- Any other new or missing column stops the collection.
- `parts` lists the source files of a year that has more than one.
- `encoding` names the text encoding of a file that is not UTF-8.
- `extra` names the columns to leave out.
- `fix` corrects a row with a known error. Each fix must match one row, or the extract stops.

The entry can also have `dates` (the date formats), `money` (the columns with
dollar signs, commas or a dash for zero) and `point` (the coordinate columns of
a point layer). The key `year` can hold another period, such as the fiscal
quarter `2015-Q1`. `period` in the spec of `tools/new_collection.py` names it.

A yearly layer without `point` reads a zipped shapefile or file geodatabase for
each year. Its years take `lacks` and `extra`, and also `member` (the layer to
read), `tiles` (read every layer, when each layer is one map tile), `where` (an
OGR SQL condition that selects rows) and `crs` (for a shapefile without a .prj).
A `url` that ends in `/` is a folder with one zipped shapefile for each map
tile. That year is due when a file in it changes. `rename` applies to every year.

A year is due when its file has a later `Last-Modified` time. To add a school
year, add its file to `files`.

A row dated more than a month ahead (`FUTURE_DAYS` in `tools/arcgis.py`)
goes to the no-date year file, with its date unchanged. A typo such as a
debt dated 2029 then makes no year file of its own. The probe and the
extract compare with the same cutoff date. When the cutoff passes the row's
date, the row moves to its year file at the next refresh.

A source often holds a few rows dated years before its real start, such as
one case investigation in 1933. `early_through` in the entry keeps them in
one file. The probe folds every year up to `early_through` into that year, and
the extract takes every row before the end of it. The asset title reads
"<YYYY> and earlier". The year stays a whole number, so a filter on `year`
still works. List the year files that the fold replaces in `retire_years`.

Every Carto probe and extract skips a row with no value except its ids
(`cartodb_id`, `objectid`). The probe and the extract use the same SQL
condition, so their row counts agree. Crime incidents held one such row,
with no date. Its "no date" year is listed in `retire_years`.

Read every year at once through S3, because HTTPS cannot list files:

```sql
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');
SELECT year, count(*) FROM read_parquet(
  's3://opendataphilly/odp-portolan/public_safety/crime_incidents/year=*/crime_incidents.parquet',
  hive_partitioning = true) GROUP BY year;
```

### Yearly rasters

A raster collection can also have one file per year. Its entry has
`kind: raster`, `mode: yearly` and `files`, as `{year: {"url": ...}}`. Each
year is one COG at `year=<YYYY>/<coll>.tif`, and its archives are at
`versions/<YYYY>/<version>.tif`.

Portolan wants one STAC Item per raster (PTL-COL-004). The Item of a year is
at `year=<YYYY>/<coll>-<YYYY>.json` in `catalog/`, and it holds the version
records of that year. Each year in `files` also has `start` and `end`, the
dates of the imagery. The Item and the collection extent use them.

A statewide raster of 1 meter pixels can unpack to more than the disk of the
runner. `stream` names the member of the ZIP, and the refresh then reads it in
place. A member with Deflate64 compression is first streamed into a ZIP that
GDAL reads. `cog_options` replaces options of the COG driver, such as `LEVEL`.

A raster of measurements, such as percent canopy, sets two more keys:

- `nodata` is the value outside the data. Every overview pixel is then the
  average of the pixels below it.
- `overview_skip` lists codes that are not measurements. The full resolution
  keeps them. No average includes them.

A year in `files` can set its own raster options, such as `stream` or `crs`:

- A `url` that ends in `/` is a folder with one zipped raster for each map tile.
  The refresh joins them. A tile that is off the grid stops the refresh.
- `members` is a pattern of file names in the ZIP. The refresh reads only those
  files, by byte range. The 2018 elevation raster is a small part of a very large ZIP.
- `layer` names a raster in a file geodatabase.
- `crs` is the code of the horizontal projection. A source that also names a
  vertical datum needs it.

To add a year, add its URL and dates to `files`.

## What a run does

The workflow starts at 07:00 UTC every day. The observed source edits fall
between 11:00 and 23:00 UTC, so a run sees the full previous day.

1. `tools/refresh.py` probes each service in `tools/sources.json`. It reads
   `editingInfo.dataLastEditDate` and the `returnCountOnly` row count. That
   is two small requests per collection. A service without `editingInfo`
   reports the current time, so it is due every `min_days`. The hash then
   decides whether a new version is published.
2. A collection is due when both conditions hold:
   - The source edited its rows after the current version.
   - At least `min_days` passed since the current version.
3. For each due collection, the tool extracts, repairs, and sorts the data
   (`tools/extract.py`). It then compares an order-independent hash of every
   row with the current version. Geometry is normalized before it is hashed,
   so two repairs of the same shape hash the same. Equal rows record the
   check in `state/checks.json` and publish nothing.

   The repair also empties the geometry of a failed geocode:
   - A point at exactly 0,0, in every collection.
   - A geometry outside the collection's `envelope` in `sources.json`,
     given as `[xmin, ymin, xmax, ymax]`. Crime incidents and 311 set one.

   The row stays. Its attributes, the source's own coordinate columns
   included, stay as the source sent them. The version records the count
   as `odp:emptied_geometries`. `odp:null_geometries` counts only the
   geometries that were null in the source.
4. `tools/check_styles.py` checks every `match` branch and `step` class
   against the new rows. A failure holds that collection back.
5. The tool stages the upload in `data_dir`:
   - The outgoing current file, downloaded from the bucket and checked
     against the checksum `collection.json` records, as
     `versions/<old version>.parquet`.
   - The new `<coll>.parquet` and `<coll>.pmtiles`.
6. `tools/stac_versions.py` moves the old version to a `version-<version>`
   asset and records the new one as the current asset of `collection.json`.
7. `tools/thumbnails.py` draws a thumbnail for each layer collection that
   has data but no thumbnail. This happens on the first extract of a new
   collection. The tool renders the default style over the staged PMTiles
   with chiitiler on `127.0.0.1`. The job summary lists each new image. A
   person must look at each one. The automatic probe finds an empty frame,
   not a bad one.
8. The workflow runs the catalog gates. `tools/upload_data.py` uploads every
   archive before it replaces any current file. `tools/publish.py` uploads
   the metadata. The workflow then runs every documented query against the
   bucket.
9. A second job commits the published `catalog/` and `state/` to `main`.

A collection that fails at any step is rolled back. Its `catalog/` folder
and its staged files return to their state before the run. The other
collections still publish. The job then fails and opens or updates the issue
"Scheduled refresh failed".

`tools/upload_data.py` refuses to replace an object under `versions/` that
is already in the bucket, even with `--force`.

## How often each collection updates

`min_days` stops a layer that the city edits every day from publishing a
version every day. Each value comes from the publisher's stated cadence. A
dataset with no stated cadence gets 7.

| Collection | Stated cadence | `min_days` |
|---|---|---|
| `dor_parcel` | Weekly | 7 |
| `li_building_footprints` | Weekly | 7 |
| `council_districts_2024` | As needed | 1 |
| Collections the City updates daily (OPA, business licenses, demolitions, unsafe and imminently dangerous buildings) | Daily | 7 |
| Every other collection | As needed, yearly, when the Census changes boundaries, or not stated | 7 |

The stated cadences come from the "Update Frequency" field on each
OpenDataPhilly dataset page, or from the page's description when the field is
absent. `odp:update_frequency` in each `collection.json` records the value.
Several pages state no cadence. The version history records the
real cadence over time. Change a value in `tools/sources.json` when the
history shows a better one.

## The LiDAR collection

The refresh skips a collection with `"mode": "once"`. `lidar_point_cloud` is the
only one. The LAS files on PASDA are too large for the workflow, and a finished
survey does not change. The scripts in `tools/lidar/` run on a PC:

1. Build the image from `tools/lidar/Dockerfile`.
2. Run `queue.sh` in a container with the years. For each year, `convert.py` writes one COPC file per map tile and compares every point with the source. `merge.py` joins the tiles into one COPC file and reads it again. Then the script deletes the tiles.
3. Compare each class with the ground height near it. If a class holds false returns, run `clean.py` in the container. It moves these points to the lower levels, so they do not hide the city in a view from far away.
4. Run `collection.py` on the PC. It writes the STAC Item of the year and stages the file.
5. Sign in with `source-coop auth login`. Run `tools/lidar/upload.py` with the staging folder. It continues an upload that stopped. It prints `VERIFIED` when the checksum of the bucket equals the local file. Do not delete the local file before that.
6. Commit the collection and push. The publish workflow uploads the metadata.

## Dates in the metadata

| Field | Where | Meaning |
|---|---|---|
| `version` | Each version asset, Collection | The version label |
| `created` | Each version asset | When this catalog extracted the rows |
| `odp:source_updated` | Each version asset, Collection | The source's `dataLastEditDate` for the rows |
| `updated` | Collection | When the current version was extracted |
| `odp:update_frequency` | Collection | The publisher's stated cadence, or `unstated` |
| `extent.temporal` | Collection | First to newest version |
| `updated` | Root and topic `catalog.json` | The newest Collection `updated` below it |

## Adding a collection

1. Write a JSON spec and run `python3 tools/new_collection.py spec.json`.
   The docstring lists the keys. The tool writes the collection folder, the
   topic links and tables, and the `tools/sources.json` entry.
2. Commit the change with `[skip ci]`. The conformance gate fails until the
   first refresh adds `updated` and the thumbnail.
3. Run the Refresh workflow with `only` set to the new ids.
4. Review each new thumbnail. To change the frame, add a `thumbnail` entry to
   `tools/sources.json` and run `tools/thumbnails.py --force --only <id>`.
5. Run `python3 tools/profile.py <id>`. Write the field notes, the quirks,
   and the example queries into the new `AGENTS.md` from that output.

## Earlier editions

A collection can hold editions that were published before the mirror
started, such as the catchment areas of earlier school years. List them,
oldest first, in `tools/history/<coll>.json`. Then run the Refresh workflow
with `only` set to the collection and `backfill` checked.

- Each edition becomes the archived version `version-<version>` at
  `versions/<version>.parquet`. The current version does not change.
- The current file is the template. A template column that an edition
  lacks is null. An edition column that the template lacks is dropped.
- Keys other than `version`, `label` and `rename` replace the keys of the
  `sources.json` entry for that edition, so an edition can come from another
  URL, layer or route.
- The run skips an edition that the archive holds already. A failed edition
  rolls back the whole backfill of that collection.

## The run queue

`tools/queue.txt` lists runs to start one after another, such as
`refresh.yml only=zoning_rco backfill=true` or `prune.yml`. The Queue workflow
runs each time a Refresh, Publish or Prune archives run ends. When no such run
is active, it starts the first line and removes it from the list.

- Add a line and push to queue a run. Run the Queue workflow by hand to start
  the first line now.
- When a run that a person or the queue started fails, the workflow writes a
  `# HOLD` line at the top of the list. It starts nothing until a person
  deletes that line.
- A failed scheduled refresh does not hold the queue.

## Numbers and dates in the documentation

The READMEs and AGENTS.md files quote no numbers measured from the data. A
refresh changes the data, so a quoted count goes stale. The docs describe
what the data holds and give queries. The current row count is
`table:row_count` in each `collection.json`.

The docs also name no extraction date. A sentence such as "Extracted
2026-08-26" is wrong after the next version, and nothing rewrites it. The
docs say that the refresh extracts each version and point to the version
list in `collection.json`. A sentence that names the first version keeps
its date, because the first version never changes.

Two gates enforce both rules on the READMEs, the AGENTS.md files, and the
`description` of the root Catalog and of every Collection:

- `tests/test_no_data_numbers.py` fails on a thousands-separated number, a
  percentage, or a recorded count. A collection's own documents are checked
  against that collection's counts. The catalog-wide documents are checked
  against every count.
- `tests/test_no_stale_dates.py` fails on an ISO date or a dated
  "extracted" claim. It also fails when the root `catalog.json` `updated`
  differs from the newest Collection `updated`.

The refresh runs both gates before it uploads, so a version never ships
with a stale claim.

## Publishing a metadata change

`.github/workflows/publish.yml` publishes `catalog/` when a change to it
lands on `main`. Fix a README, merge, and the bucket follows. The workflow
runs the gates, then `tools/check_sync.py`, then `tools/publish.py`. It
uploads metadata only and never deletes. It shares the `catalog-write`
concurrency group with the refresh, so the two never run at once. A refresh
that waits for the group reads the newest commit on `main` when it starts.

## Why there is no Iceberg table

The yearly collections are laid out so that a static Apache Iceberg table can
index them later without a copy. Each year is one immutable file, and every
year has the same schema. The incubating Portolan Iceberg convention
(`specs/incubating/iceberg.md`, portolan-spec#201) describes this case. It
registers the published GeoParquet files with `add_files` and adds an
`iceberg` asset with the role `metadata`.

No tool writes that table today:

- Iceberg format v2 has no geometry type. Format v3 has one, and the
  convention requires it.
- pyiceberg 0.12 cannot write format v3 (apache/iceberg-python#1551).
- `gpio convert iceberg` writes a v3 table, but only on the geoparquet-io
  `main` branch. It copies the rows into a new table, reads one input file,
  and cannot append.
- `portolan-cli --backend iceberg` needs a catalog server and keeps a second
  copy of the rows. Its static mode is not built.

The pipeline this one copies, [phl-housing-demo](https://github.com/nlebovits/phl-housing-demo),
removed its Iceberg tables for the first two reasons.

Revisit it when pyiceberg writes v3, or when portolan-cli ships the static
mode. The new step then runs after the publish. It writes
`<coll>/iceberg/metadata/`, adds the `iceberg` asset and the `iceberg:*`
fields, and checks that the table row count equals the GeoParquet row count.
It adds no data files.

## Credentials

The workflow signs in to the Source data proxy with GitHub OIDC. No key is
stored. Set this up once:

1. On source.coop, open the `opendataphilly` organization, then the gear
   icon, then **Service Accounts**. The account is
   `opendataphilly--portolan-sync`.
2. Give it **Read and write** access to the `odp-portolan` product.
3. Under **Signs in with**, add a **GitHub workflow** for the repository
   `rcheetham/ODP-Portolan` and the environment `source-coop`. Change this
   when the repository moves.
4. In the GitHub repository settings, create the environment `source-coop`.
   Limit its deployment branches to `main`. Do not add required reviewers,
   because the daily run would wait for an approval.
5. Add a repository variable `SOURCE_SA_ID` that holds the service account
   ID.

The environment trust means a pull request job can never get write
credentials. The job requests credentials after the extract, so the
one-hour token covers only the upload.

The proxy addresses the bucket as `s3://opendataphilly/odp-portolan` at the
endpoint `https://data.source.coop`. `write_prefix` in `catalog.publish.yaml`
already has that form, so the workflow sets only `AWS_ENDPOINT_URL_S3`. A
maintainer who publishes by hand signs in with the `source-coop` CLI and sets
the same endpoint.

## Running it by hand

```bash
python3 -m venv .venv
.venv/bin/pip install -r tools/requirements-refresh.txt
sudo apt-get install -y tippecanoe gdal-bin
export PUBLISH_DATA_DIR=../refresh-staging
.venv/bin/python3 tools/refresh.py --dry-run
.venv/bin/python3 tools/refresh.py --only dor_parcel
```

### Point layer tiles

tippecanoe thins points by 2.5x per zoom below its base zoom. Its default base
zoom is the max zoom, 16 for a city layer. At zoom 10, polling places kept
10 of 1,703 points. `make_pmtiles` in `tools/refresh.py` adds flags for a
point layer:

- Up to `ALL_POINTS_MAX` rows (50,000): `-r1`. Every point shows at every zoom.
- More rows: `-B12`. Points thin only below zoom 12.

Polygon and line layers keep the defaults. `--retile` rebuilds the tiles of
every point layer from the published GeoParquet. It sends no request to a
source and records no data version. The workflow input `retile` runs it.

`--force` ignores `min_days` and the edit date. It still records no version
when the rows are unchanged.

On a yearly collection, `--force` re-extracts every year. A year with
unchanged rows records no version. Use it after a change to the extract,
such as a new `envelope`. Each year asset records its own `odp:bbox`, and
the collection bbox is the union of them. A year with unchanged rows and no
`odp:bbox` gets one from the new extract, with no new version.

An upload of a large collection takes minutes on a home connection. The
first refresh moved 1.0 GB at about 0.5 to 1.8 MB/s. Run it in the
background, or let the workflow do it.

To run the workflow by hand, use **Run workflow** on the Actions tab. The
inputs are `only`, `force`, and `dry_run`. The workflow publishes only from
`main`.

## When a run fails

- **"the bucket is at version X, which this checkout does not have"**: a
  run published and then failed to commit. Download the run's
  `refreshed-metadata` artifact, copy it over `catalog/` and `state/`, and
  commit it. Then run the refresh again. The publish workflow stops with
  the same message from `tools/check_sync.py`, for the same reason.
- **"does not match the checksum of version X"**: the current file in the
  bucket changed outside the refresh. Find out what wrote it before you do
  anything else.
- **A style failure**: the new rows broke a legend. Fix the style, verify it
  against the new data, and run the refresh for that collection.
- **"the source changed mid-extract"**: the publisher edited during the
  extract. The next run retries.
