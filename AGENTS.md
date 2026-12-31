# AGENTS.md — repository guidance

This file is about working on the repository. For working with the data, read
[catalog/AGENTS.md](catalog/AGENTS.md), which publishes.

## This Repository

The metadata and refresh pipeline for the OpenDataPhilly Portolan catalog. It
mirrors OpenDataPhilly datasets as GeoParquet and PMTiles on Source
Cooperative at `opendataphilly/odp-portolan`. STAC JSON, styles, thumbnails, and
documentation live here; the data lives in the bucket. The design follows
[nlebovits/phl-housing-demo](https://github.com/nlebovits/phl-housing-demo);
read its `docs/refresh.md` before changing the refresh.

### One publisher: the scheduled refresh

The refresh workflow is the only tool that writes data to the bucket. See
[docs/refresh.md](docs/refresh.md).

There is one exception, the collection `lidar_point_cloud`. A PC converts the
LAS files once and uploads the result with `tools/lidar/upload.py`, because the
files are too large for the workflow. Its entry in `tools/sources.json` has
`"mode": "once"`, so the refresh skips it. See
[docs/refresh.md](docs/refresh.md#the-lidar-collection).

- `tools/refresh.py` probes each source in `tools/sources.json` and extracts
  what changed. It stages the archive of the outgoing version and the new
  current files, then records the new version in `collection.json`.
- `tools/upload_data.py` uploads the staged data. Archives under `versions/`
  go first, and it refuses to replace one that is already in the bucket.
  It deletes only a retired year of a yearly collection, after it finds
  that year's archive in the bucket. See [docs/refresh.md](docs/refresh.md).
- `tools/publish.py` uploads everything under `catalog/`.
- `.github/workflows/publish.yml` runs `tools/publish.py` when a change to
  `catalog/` lands on `main`. It uploads metadata only.

Never run `portolan push` on this catalog. It rewrites the current file
without archiving the version it replaces. Never edit the version assets in
`collection.json` by hand. Each names an archived file and its checksum.

Run the refresh only from `main`. When a run publishes and then fails to
commit, git falls behind the bucket, and the next run stops. Commit the run's
`refreshed-metadata` artifact first.

### The catalog index

`tools/catalog_index.py` writes `catalog/collections.parquet` just before
each publish. It has one row for each catalog and collection, in the layout
of the portolan-spec incubating STAC-GeoParquet catalog index. A client
searches every collection with one query. The root `catalog.json` links to
it with `rel: "data"`. The file is generated in CI and never committed. Its
href is absolute, because the file is not on disk in a checkout.

### Topic subcatalogs

Each collection lives at `catalog/<topic>/<coll>/`, and the bucket mirrors
that path. `stac_versions.rel` finds a collection's folder, so no tool
hard-codes the topic. A new collection needs a `child` link in its topic
`catalog.json`, and a new topic needs one in the root `catalog.json`.
`stac_versions.stamp_catalog` keeps `updated` on every Catalog.

### Every documented query has to run

`tests/test_queries.py` runs every SQL block in the `AGENTS.md` files under
`catalog/` against the published bucket. Set `QUERY_CHECK_REMOTE=0` to skip
the network.

### Styles are verified against the data

Every `match` branch and `step` boundary in `catalog/**/styles/*.json` must
hold rows. `tools/check_styles.py` checks this on every refresh, and a refresh
that breaks a legend is held back.

### The publish boundary

`catalog/` is the published catalog. Everything in it is published, and
nothing outside it ever is. Do not move a file into `catalog/` to make it
publish, and do not add a path outside `publish_dir` to `tools/publish.py`.
The boundary is the only thing standing between a scratch file and a public
bucket, and it holds because it is structural rather than a list of
exclusions.

### Data never enters git

Never commit a GeoParquet, COG, PMTiles, Zarr, or COPC file. If a gate needs
bytes to check, generate them in CI. Git keeps every version of a binary
forever and deleting it later reclaims nothing.

### The conformance allow-list

`ACCEPTED` in `tests/test_conformance.py` ships empty. Never add an entry
without a matching row in `docs/conformance.md` giving the rule, where it
fires, why it is accepted, and the issue tracking its removal.

### Published agent guides

Every claim in a `catalog/**/AGENTS.md` is either quoted from a source or
measured from the data. An invented join key or column name produces a
confident wrong answer that nothing downstream catches.

### Column definitions from the City metadata catalog

`tools/city_metadata.py` copies the field definitions from the City's
metadata catalog (metadata.phila.gov) into the `description` of each column
in `table:columns`. It also adds a `describedby` link to the catalog page.
The refresh keeps the descriptions. Run the script again after a source adds
columns, or after a new collection's first refresh. Its report lists the
columns without a definition. A field note quotes these definitions. When a
definition disagrees with the data, the field note says so.

### Drafting field notes

`tools/draft_field_notes.py` measures each column of a published file and
drafts the "Schema & field notes", "Data quality & usage notes" and
"Example queries" sections. Each statement in a draft is measured. Read the
draft, add what the columns mean, then splice it with `--splice`. Run every
query before you commit.

### The links back to this repository

`catalog/catalog.json` carries a `vcs` link and an `issues` link to this
repository. Update both if the repository moves. The Portolan spec recommends these two links for a git-backed catalog. See
[git-backed catalogs](https://github.com/portolan-sdi/portolan-spec/blob/main/specs/best-practices/git-backed-catalogs.md),
which merged in August 2026.

Keep both hrefs absolute. The repository sits outside the published catalog,
so a relative href resolves against the public base URL. Each placeholder
holds a `://`, because `tests/test_links.py` treats an href without one as a
path and looks for it on disk.
