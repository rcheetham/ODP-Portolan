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

### Publishing

Publish on merge: a workflow will run `tools/publish.py --confirm` when a
change to `catalog/` lands on `main`, and a scheduled refresh will be the only
writer of data. Until those workflows land, nothing publishes automatically.
Never run `portolan push` on this catalog; it does not archive the version it
replaces.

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

### The links back to this repository

`catalog/catalog.json` carries a `vcs` link and an `issues` link to this
repository. Update both if the repository moves. The Portolan spec recommends these two links for a git-backed catalog. See
[git-backed catalogs](https://github.com/portolan-sdi/portolan-spec/blob/main/specs/best-practices/git-backed-catalogs.md),
which merged in August 2026.

Keep both hrefs absolute. The repository sits outside the published catalog,
so a relative href resolves against the public base URL. Each placeholder
holds a `://`, because `tests/test_links.py` treats an href without one as a
path and looks for it on disk.
