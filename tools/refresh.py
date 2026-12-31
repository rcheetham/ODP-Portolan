#!/usr/bin/env python3
"""Refresh the catalog from its ArcGIS sources, one version per change.

For each collection in ``tools/sources.json``:

1. Probe the service: ``dataLastEditDate`` and ``returnCountOnly``.
2. Skip it unless it is due. A collection is due when the source edited its
   rows after the current version (or the last no-op check), and at least
   ``min_days`` have passed since the current version. ``min_days`` comes
   from the publisher's stated cadence, so a layer the city touches daily
   but publishes weekly gets a version at most weekly.
3. Extract, repair and sort (``tools/extract.py``). Skip the version when
   the row content hash equals the current one.
4. Check the styles against the new rows (``tools/check_styles.py``).
5. Stage the upload in ``data_dir``:
   - the outgoing current file at ``<coll>/versions/<version>.parquet``,
     downloaded and checked against the checksum the Collection records
   - the new ``<coll>/<coll>.parquet`` and ``<coll>/<coll>.pmtiles``
6. Record the new version in ``collection.json`` (``tools/stac_versions.py``).

A yearly collection runs the same steps for each year that changed: a new
year, a changed row count, or a newer edit time. With no edit column, the
newest two years are extracted every ``min_days`` and the hash decides.
The vector tiles hold the newest year only.

After the last collection, the root ``catalog.json`` takes the ``updated``
of the newest Collection.

A collection that fails at any step is rolled back: its ``catalog/`` folder
and its staged files return to their state before the run. The others go on.
Nothing here uploads. The workflow runs the gates, then ``upload_data.py``
(archives first) and ``publish.py``.

    python3 tools/refresh.py --dry-run          # what is due, and why
    python3 tools/refresh.py                    # refresh what is due
    python3 tools/refresh.py --only dor_parcel --force
"""
from __future__ import annotations

import argparse
import functools
import json
import shutil
import sys
import tempfile
import traceback
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import arcgis  # noqa: E402
import check_styles  # noqa: E402
import check_sync  # noqa: E402
import extract as extractor  # noqa: E402
import gtfs  # noqa: E402
import history  # noqa: E402
import stac_versions as stac  # noqa: E402
from publish import ROOT, load_config  # noqa: E402

STATE = ROOT / "state" / "checks.json"
USER_AGENT = "odp-portolan-refresh (+https://github.com/rcheetham/ODP-Portolan)"


def parse(ts: str) -> datetime:
    return datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def load_state() -> dict:
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(state: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


def decide(collection: str, entry: dict, probe: arcgis.SourceState,
           current: dict | None, state: dict, now: datetime) -> tuple[bool, str]:
    """Whether a collection is due, and a sentence saying why.

    ``current`` is the current version asset of the Collection, or None.
    """
    if current is None:
        return True, "no version yet"
    known = max(filter(None, [
        current.get("odp:source_updated"),
        state.get(collection, {}).get("source_updated"),
    ]), default=None)
    # Carto records no edit time, so a changed row count is also an edit.
    # A file reports no row count, so only its edit time decides.
    old_count = current.get("table:row_count", probe.count)
    count = old_count if probe.count is None else probe.count
    if known and probe.data_last_edit <= known and count == old_count:
        return False, f"source unchanged since {known}"
    # min_days runs from the last check, so a source that always reports a
    # new edit time is extracted once per min_days, not daily.
    checked = state.get(collection, {}).get("checked")
    last = max(parse(current["created"]), parse(checked)) if checked else parse(current["created"])
    due = last + timedelta(days=entry["min_days"])
    if now < due:
        return False, (f"source edited {probe.data_last_edit}, but the current "
                       f"version is {last:%Y-%m-%d}; next due {due:%Y-%m-%d}")
    if count != old_count:
        return True, f"row count changed from {old_count} to {count}"
    return True, f"source edited {probe.data_last_edit}"


GONE = "gone from the source"
# The bucket keys upload_data.py deletes, each after its archive is in the bucket.
DELETIONS = "deletions.txt"


def due_years(probe: arcgis.SourceState, years: dict, known: dict) -> dict[str, str]:
    """Each year of a yearly collection to extract again, with the reason.

    ``years`` holds the current asset of each year. ``known`` holds edit
    times that an earlier run checked and found no change in the rows.
    """
    recent = sorted(y for y in probe.years if y != stac.NULL_YEAR)[-2:]
    due = {}
    for year, now in probe.years.items():
        asset = years.get(year)
        seen = max(filter(None, [asset and asset.get("odp:source_updated"), known.get(year)]),
                   default=None)
        if asset is None:
            due[year] = "new year"
        elif now["count"] is not None and now["count"] != asset["table:row_count"]:  # a file has none
            due[year] = f"row count changed from {asset['table:row_count']} to {now['count']}"
        elif now["edited"] and (seen is None or now["edited"] > seen):
            due[year] = f"edited {now['edited']}"
        elif not now["edited"] and year in recent:
            # shortcut: an older year with no edit column reopens only when its count changes.
            due[year] = "recent year"
    for year in years.keys() - probe.years.keys():
        due[year] = GONE
    return due


def decide_yearly(collection: str, entry: dict, probe: arcgis.SourceState,
                  years: dict, state: dict, now: datetime) -> tuple[bool, str]:
    if not years:
        return True, "no version yet"
    mine = state.get(collection, {})
    due = due_years(probe, years, mine.get("years", {}))
    if not due:
        return False, "no year changed"
    created = max(parse(a["created"]) for a in years.values())
    last = max(created, parse(mine["checked"])) if mine.get("checked") else created
    when = last + timedelta(days=entry["min_days"])
    why = "; ".join(f"{y}: {r}" for y, r in sorted(due.items()))
    if now < when:
        return False, f"{why}; next due {when:%Y-%m-%d}"
    return True, why


def download(url: str, out: Path) -> None:
    """Fetch a public object. data.source.coop answers 403 to urllib's
    default User-Agent, so the request names this tool."""
    out.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=600) as response, \
            out.open("wb") as fh:
        shutil.copyfileobj(response, fh)


# A point layer up to this many rows keeps every point at every zoom.
ALL_POINTS_MAX = 50_000
# A larger point layer thins from this zoom up, not from its max zoom.
POINT_BASE_ZOOM = 12


def point_args(parquet: Path) -> list[str]:
    """The tippecanoe flags that keep a point layer visible at city zoom.

    tippecanoe thins points by 2.5x per zoom below its base zoom, which is
    the max zoom (16 for a city layer). At zoom 10 that leaves well under
    1 point in 100. Polygons and lines keep the defaults.
    """
    import pyarrow.parquet as pq

    meta = pq.ParquetFile(parquet).metadata
    geo = json.loads((meta.metadata or {}).get(b"geo", b"{}"))
    kinds = set(geo.get("columns", {}).get("geometry", {}).get("geometry_types", []))
    if not kinds or not kinds <= {"Point", "MultiPoint"}:
        return []
    if meta.num_rows <= ALL_POINTS_MAX:
        return ["-r1"]
    return [f"-B{POINT_BASE_ZOOM}"]


def make_pmtiles(parquet: Path, out: Path, layer: str) -> None:
    """Build PMTiles the way ``portolan add --pmtiles`` built the originals.

    Point layers also get ``point_args``. gpio has no option for them, so
    they are appended to the tippecanoe command gpio builds.

    tippecanoe writes a progress line per tile to the inherited stderr, tens
    of kilobytes for one small layer. The output goes to a file and is shown
    only when the build fails.
    """
    import os

    import geoparquet_io.core.pmtiles as gpio_pmtiles
    from geoparquet_io.api.ops import create_pmtiles

    extra = point_args(parquet)
    build = gpio_pmtiles._build_tippecanoe_command
    # shortcut: wraps a private gpio function, pinned in requirements-refresh.txt.
    # Replace it when gpio takes extra tippecanoe flags.
    gpio_pmtiles._build_tippecanoe_command = lambda *a, **k: build(*a, **k) + extra

    with tempfile.TemporaryFile() as log:
        saved = os.dup(2), os.dup(1)
        sys.stdout.flush()
        sys.stderr.flush()
        os.dup2(log.fileno(), 2)
        os.dup2(log.fileno(), 1)
        try:
            create_pmtiles(str(parquet), str(out), layer=layer, force=True)
        except Exception as exc:
            log.seek(0)
            tail = log.read().decode(errors="replace")[-3000:]
            raise RuntimeError(f"PMTiles build failed: {exc}\n{tail}") from exc
        finally:
            gpio_pmtiles._build_tippecanoe_command = build
            os.dup2(saved[0], 2)
            os.dup2(saved[1], 1)
            os.close(saved[0])
            os.close(saved[1])


class Context:
    def __init__(self, config: dict, sources: dict, now: datetime):
        self.public_base = config["public_base"].rstrip("/")
        self.catalog = ROOT / config["publish_dir"]
        data_dir = config.get("data_dir")
        if not data_dir:
            sys.exit("set data_dir in catalog.publish.yaml or PUBLISH_DATA_DIR")
        self.data = (ROOT / data_dir).resolve()
        self.sources = sources
        self.now = now
        self.stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        self.force = False


def assert_in_sync(ctx: Context, collection: str) -> None:
    """Refuse to run when the bucket holds a version git does not.

    That happens when a run published and then failed to commit. A refresh
    from the older checkout would archive the wrong file under the wrong
    label, and the bucket and git would disagree about history.
    """
    remote = check_sync.ahead_of(ctx.catalog, ctx.public_base, collection)
    if remote is not None:
        raise RuntimeError(
            f"{collection}: the bucket is at version {remote}, which this "
            "checkout does not have. Commit the published catalog/ state "
            "before refreshing again."
        )


def archive_current(ctx: Context, collection: str, asset: dict,
                    year: str | None = None, out: Path | None = None) -> Path:
    """Stage the outgoing current file as ``versions/<version>.parquet``.

    The bytes come from the public URL and must match the checksum the
    Collection records, so the archive is exactly what readers had.
    """
    label = asset["version"]
    ext = Path(asset["href"]).suffix
    out = out or stac.archive_path(ctx.data, stac.rel(ctx.catalog, collection), label, year, ext)
    if not out.exists():
        download(asset["href"], out)
    if stac.multihash(out) != asset["file:checksum"]:
        out.unlink()
        raise RuntimeError(
            f"{collection}: {asset['href']} does not match the checksum of "
            f"version {label}; the published file changed outside the refresh"
        )
    return out


def refresh_one(ctx: Context, collection: str, probe: arcgis.SourceState,
                state: dict) -> str:
    entry = ctx.sources["collections"][collection]
    assert_in_sync(ctx, collection)
    now = stac.current(ctx.catalog, collection)
    folder = stac.rel(ctx.catalog, collection)
    ext = ".tif" if entry["kind"] == "raster" else ".parquet"
    previous = stac.current_href(ctx.public_base, folder, ext) if now else None

    with tempfile.TemporaryDirectory(prefix=f"refresh-{collection}-") as tmp:
        new = Path(tmp) / f"{collection}{ext}"
        result = extractor.extract(collection, new, ctx.sources)
        if now and extractor.same_rows(new, result.content_hash, now.get("odp:content_hash")):
            state[collection] = {"source_updated": probe.data_last_edit,
                                 "checked": ctx.stamp}
            stac.note_hash(catalog=ctx.catalog, collection=collection, key=collection,
                           digest=result.content_hash)
            return f"rows unchanged since version {now['version']}"

        if ext == ".parquet":  # a raster's legend comes from its class list, not a style
            problems = check_styles.check(collection, str(new), previous, ctx.catalog)
            if problems:
                raise StyleError(problems)

        if now:
            archive_current(ctx, collection, now)
        label = stac.next_version(ctx.catalog, collection, ctx.stamp[:10])
        current = ctx.data / folder / f"{collection}{ext}"
        current.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(new, current)

    pmtiles = None
    if entry["kind"] == "layer":
        pmtiles = ctx.data / folder / f"{collection}.pmtiles"
        make_pmtiles(current, pmtiles, collection)

    stac.add_version(
        catalog=ctx.catalog, collection=collection, version=label,
        parquet=current, pmtiles=pmtiles, public_base=ctx.public_base,
        source_updated=probe.data_last_edit, created=ctx.stamp,
        extra={"odp:content_hash": result.content_hash,
               "odp:repaired_geometries": result.repaired,
               "odp:null_geometries": result.null_geometries,
               "odp:emptied_geometries": result.emptied_geometries},
        update_frequency=entry["update_frequency"],
        frequency_source=entry["frequency_source"],
    )
    state.pop(collection, None)
    return f"version {label}: " + ("COG" if ext == ".tif" else f"{result.rows} rows")


def refresh_gtfs(ctx: Context, collection: str, probe: arcgis.SourceState,
                 state: dict) -> str:
    """refresh_one for a GTFS feed: every table of a release at once."""
    entry = ctx.sources["collections"][collection]
    assert_in_sync(ctx, collection)
    folder = stac.rel(ctx.catalog, collection)
    held = stac.gtfs_assets(stac.load(ctx.catalog, collection)["assets"], collection)
    now = held.get(collection)
    with tempfile.TemporaryDirectory(prefix=f"refresh-{collection}-") as tmp:
        tmp = Path(tmp)
        feed = gtfs.feed_zip(extractor.fetch(arcgis.file_url(entry), tmp), entry.get("member"),
                             tmp / f"{collection}.zip")
        digest = gtfs.content_hash(feed)
        if now and digest == now.get("odp:content_hash"):
            state[collection] = {"source_updated": probe.data_last_edit, "checked": ctx.stamp}
            return f"feed unchanged since version {now['version']}"
        tables = gtfs.convert(feed, tmp / "tables")
        gone = sorted(k[len(collection) + 1:] for k in held if k != collection
                      and k[len(collection) + 1:] not in tables)
        if gone:
            raise RuntimeError(f"{collection}: the new release drops {', '.join(gone)}. "
                               "Decide by hand how the archive handles a table that ends.")
        for asset in held.values():
            name = Path(asset["href"]).name
            archive_current(ctx, collection, asset,
                            out=ctx.data / folder / "versions" / asset["version"] / name)
        label = stac.next_version(ctx.catalog, collection, ctx.stamp[:10])
        staged = ctx.data / folder
        staged.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(feed, staged / feed.name)
        for name, table in tables.items():
            shutil.copyfile(table, staged / table.name)
        pmtiles = staged / f"{collection}.pmtiles"
        make_pmtiles(gtfs.lines(tables, tmp / "lines.parquet"), pmtiles, collection)
        stac.add_gtfs_version(
            catalog=ctx.catalog, collection=collection, version=label, feed=staged / feed.name,
            tables={n: staged / t.name for n, t in tables.items()}, pmtiles=pmtiles,
            public_base=ctx.public_base, source_updated=probe.data_last_edit, created=ctx.stamp,
            extra={"odp:content_hash": digest, "odp:feed_version": gtfs.feed_version(feed)},
            update_frequency=entry["update_frequency"], frequency_source=entry["frequency_source"])
    state.pop(collection, None)
    return f"version {label}: {len(tables)} tables"


def refresh_history(ctx: Context, collection: str, probe, state: dict) -> str:
    """Archive each edition in tools/history/<coll>.json that the archive lacks."""
    import copy

    assert_in_sync(ctx, collection)
    folder = stac.rel(ctx.catalog, collection)
    now = stac.current(ctx.catalog, collection)
    if now is None:
        raise RuntimeError(f"{collection}: a backfill needs a current version as its template")
    held = set(stac.versions(ctx.catalog, collection))
    done = []
    with tempfile.TemporaryDirectory(prefix=f"history-{collection}-") as tmp:
        tmp = Path(tmp)
        template = ctx.data / folder / f"{collection}.parquet"  # staged by this run's refresh
        if not template.exists():
            template = archive_current(ctx, collection, now, out=tmp / "template.parquet")
        for edition in history.editions(collection):
            version = edition["version"]
            if version in held:
                continue
            sources = copy.deepcopy(ctx.sources)
            sources["collections"][collection].update(
                {k: v for k, v in edition.items() if k not in ("version", "label", "rename", "compute")})
            raw = tmp / f"{version}.raw.parquet"
            result = extractor.extract(collection, raw, sources)
            out = stac.archive_path(ctx.data, folder, version)
            report = history.conform(raw, template, out, edition.get("rename", {}),
                                     edition.get("compute"))
            stac.add_archive(catalog=ctx.catalog, collection=collection, version=version,
                             parquet=out, public_base=ctx.public_base, created=ctx.stamp,
                             label=edition["label"],
                             extra={"odp:content_hash": extractor.content_hash(out),
                                    "odp:repaired_geometries": result.repaired,
                                    "odp:null_geometries": result.null_geometries,
                                    "odp:emptied_geometries": result.emptied_geometries})
            print(f"     {collection:24} {version}: {result.rows} rows; empty "
                  f"{', '.join(report['blank']) or 'none'}; dropped "
                  f"{', '.join(report['dropped']) or 'none'}", flush=True)
            done.append(version)
    return f"archived {len(done)} edition(s): {', '.join(done) or 'none new'}"


class ColumnsAdded(RuntimeError):
    """A year has every recorded column and new ones. guarded() redoes every year."""

    def __init__(self, collection: str, year: str, columns: list[dict]):
        super().__init__(f"{collection}: {year} has new columns")
        self.columns = columns


def only_added(old: list[dict], new: list[dict]) -> bool:
    """True when ``new`` keeps every column of ``old``, with its type, and adds some."""
    types = {c["name"]: c["type"] for c in new}
    return len(new) > len(old) and all(types.get(c["name"]) == c["type"] for c in old)


def refresh_years(ctx: Context, collection: str, probe: arcgis.SourceState,
                  state: dict, accept: list[dict] | None = None) -> str:
    """refresh_one for a yearly collection: one file per changed year.

    ``accept`` is a new column list. Every year is extracted again, and each
    must have exactly those columns.
    """
    entry = ctx.sources["collections"][collection]
    assert_in_sync(ctx, collection)
    folder = stac.rel(ctx.catalog, collection)
    raster = entry["kind"] == "raster"
    ext = ".tif" if raster else ".parquet"
    years = stac.years(ctx.catalog, collection)
    mine = state.setdefault(collection, {})
    known = mine.setdefault("years", {})
    newest = max(y for y in probe.years if y != stac.NULL_YEAR)
    due = due_years(probe, years, known) if years else dict.fromkeys(probe.years, "new year")
    if ctx.force or not due or accept:  # a forced run checks every year
        due = {**dict.fromkeys(probe.years, "columns added" if accept else "forced"), **due}
    gone = sorted(y for y, r in due.items() if r == GONE)
    unlisted = [y for y in gone if y not in entry.get("retire_years", [])]
    if unlisted:
        raise RuntimeError(f"{collection}: year(s) {', '.join(unlisted)} are gone from the "
                           "source. Decide by hand what the archive does with them. To "
                           "archive and remove them, list them in retire_years.")
    if gone and raster:
        raise RuntimeError(f"{collection}: a raster year cannot retire yet. Keep its entry in files")
    retired = []
    for year in gone:
        archive_current(ctx, collection, years[year], year)
        key = stac.retire_year(catalog=ctx.catalog, collection=collection, year=year,
                               public_base=ctx.public_base, created=ctx.stamp)
        # In the staged folder, so a rollback of the collection drops it too.
        with (ctx.data / folder / DELETIONS).open("a", encoding="utf-8") as out:
            out.write(f"{key} {folder}/versions/{year}/{years[year]['version']}.parquet\n")
        known.pop(year, None)
        retired.append(f"{year} retired")
        del due[year]
        del years[year]
    label = stac.next_version(ctx.catalog, collection, ctx.stamp[:10])
    columns = stac.load(ctx.catalog, collection).get("table:columns") if years else None
    # Compare names and types only. A description is metadata, not schema.
    columns = [{"name": c["name"], "type": c["type"]} for c in columns] if columns else None
    columns = accept or columns
    changed = []
    for year in sorted(due):
        old = years.get(year)
        with tempfile.TemporaryDirectory(prefix=f"refresh-{collection}-{year}-") as tmp:
            new = Path(tmp) / f"{collection}{ext}"
            result = extractor.extract(collection, new, ctx.sources, year=year)
            if old and extractor.same_rows(new, result.content_hash, old.get("odp:content_hash")):
                known[year] = probe.years[year]["edited"] or ctx.stamp
                stac.note_hash(catalog=ctx.catalog, collection=collection,
                               key=f"{collection}-{year}", digest=result.content_hash)
                if not raster and old.get("odp:bbox") != stac.parquet_facts(new)["bbox"]:
                    # Same rows, so no new version. The bbox can still differ:
                    # a year recorded before odp:bbox, or before the geo bbox was fixed.
                    stac.note_bbox(catalog=ctx.catalog, collection=collection, year=year,
                                   parquet=new)
                continue
            have = None if raster else stac.parquet_facts(new)["columns"]
            if columns and have != columns and not accept and only_added(columns, have):
                raise ColumnsAdded(collection, year, have)  # the source added a field
            if columns and have != columns:
                raise RuntimeError(f"{collection}: the columns of {year} differ from the "
                                   "other years; every partition needs one schema")
            if year == newest and not raster:  # a raster has no style
                href = stac.year_href(ctx.public_base, folder, year) if old else None
                problems = check_styles.check(collection, str(new), href, ctx.catalog)
                if problems:
                    raise StyleError(problems)
            if old:
                archive_current(ctx, collection, old, year)
            current = stac.year_path(ctx.data, folder, year, ext)
            current.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(new, current)
        if raster:
            stac.add_item_version(
                catalog=ctx.catalog, collection=collection, year=year, version=label, cog=current,
                public_base=ctx.public_base, source_updated=probe.years[year]["edited"],
                created=ctx.stamp, extra={"odp:content_hash": result.content_hash},
                source=entry["files"][year], update_frequency=entry["update_frequency"],
                frequency_source=entry["frequency_source"])
            known.pop(year, None)
            changed.append(year)
            continue
        pmtiles = None
        if year == newest and entry["kind"] == "layer":
            pmtiles = ctx.data / folder / f"{collection}.pmtiles"
            make_pmtiles(current, pmtiles, collection)
        stac.add_version(
            catalog=ctx.catalog, collection=collection, version=label, year=year,
            span=(f"{year} and earlier" if year == str(entry.get("early_through")) else None),
            parquet=current, pmtiles=pmtiles, public_base=ctx.public_base,
            source_updated=probe.years[year]["edited"], created=ctx.stamp,
            extra={"odp:content_hash": result.content_hash,
                   "odp:repaired_geometries": result.repaired,
                   "odp:null_geometries": result.null_geometries,
                   "odp:emptied_geometries": result.emptied_geometries},
            update_frequency=entry["update_frequency"],
            frequency_source=entry["frequency_source"],
        )
        known.pop(year, None)
        changed.append(year)
    mine["checked"] = ctx.stamp
    if not changed:
        return "; ".join(retired + [f"rows unchanged in {', '.join(sorted(due))}"] * bool(due))
    return "; ".join(retired + [f"version {label}: {', '.join(changed)}"])


def retile(ctx: Context, collection: str) -> str:
    """Build the tiles again from the published file, with no new data version.

    For a yearly collection the tiles cover the newest year, as a refresh
    builds them. The tiles asset records the new size and checksum.
    """
    doc = stac.load(ctx.catalog, collection)
    tiles = doc["assets"].get(f"{collection}-tiles")
    data = stac.newest_data(doc, collection)
    if tiles is None or "href" not in data:
        return "no tiles or no published data"
    folder = stac.rel(ctx.catalog, collection)
    with tempfile.TemporaryDirectory(prefix=f"retile-{collection}-") as tmp:
        parquet = Path(tmp) / f"{collection}.parquet"
        download(data["href"], parquet)
        if stac.multihash(parquet) != data["file:checksum"]:
            raise RuntimeError(f"{collection}: {data['href']} does not match its checksum")
        flags = point_args(parquet)
        if not flags:
            return "not a point layer"
        out = ctx.data / folder / f"{collection}.pmtiles"
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            make_pmtiles(parquet, out, collection)
        except Exception:
            out.unlink(missing_ok=True)  # never upload a partial archive
            raise
    tiles.update(stac.file_fields(out))
    doc["updated"] = ctx.stamp
    stac.write_json(ctx.catalog / folder / "collection.json", doc)
    return f"tiles rebuilt with {' '.join(flags)}"


class StyleError(Exception):
    def __init__(self, problems: list[str]):
        super().__init__("\n".join(problems))
        self.problems = problems


def guarded(ctx: Context, collection: str, probe, state: dict, run=None) -> dict:
    """refresh_one, with the collection rolled back if it raises."""
    folder = ctx.catalog / stac.rel(ctx.catalog, collection)
    staged = ctx.data / stac.rel(ctx.catalog, collection)
    with tempfile.TemporaryDirectory() as tmp:
        saved_catalog = Path(tmp) / "catalog"
        shutil.copytree(folder, saved_catalog)
        saved_data = Path(tmp) / "data"
        if staged.exists():
            shutil.copytree(staged, saved_data)
        try:
            run = run or (refresh_gtfs if ctx.sources["collections"][collection].get("mode") == "gtfs"
                          else refresh_years if probe.years is not None else refresh_one)
            return {"status": "ok", "detail": run(ctx, collection, probe, state)}
        except Exception as exc:  # noqa: BLE001 - report, roll back, go on
            shutil.rmtree(folder)
            shutil.copytree(saved_catalog, folder)
            shutil.rmtree(staged, ignore_errors=True)
            if saved_data.exists():
                shutil.copytree(saved_data, staged)
            if isinstance(exc, ColumnsAdded):
                print(f"     {collection:24} {exc}; extracting every year again", flush=True)
                return guarded(ctx, collection, probe, state,
                               run=functools.partial(refresh_years, accept=exc.columns))
            kind = "style" if isinstance(exc, StyleError) else "error"
            detail = str(exc) if kind == "style" else traceback.format_exc()
            return {"status": kind, "detail": detail}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", help="comma-separated collection ids")
    parser.add_argument("--force", action="store_true",
                        help="ignore min_days and the source edit date")
    parser.add_argument("--dry-run", action="store_true",
                        help="print what is due and stop")
    parser.add_argument("--retile", action="store_true",
                        help="rebuild the tiles of point layers from the published data; "
                             "no probe and no extract")
    parser.add_argument("--backfill", action="store_true",
                        help="after the refresh, archive the editions in tools/history/ "
                             "that each collection lacks")
    parser.add_argument("--report", type=Path,
                        help="write the outcome per collection as JSON")
    args = parser.parse_args()

    config = load_config()
    sources = arcgis.load_sources()
    ctx = Context(config, sources, datetime.now(timezone.utc))
    ctx.force = args.force
    # A "once" collection was built by hand from a source that does not change.
    names = sorted(n for n, e in sources["collections"].items() if e.get("mode") != "once")
    if args.only:
        names = [n.strip() for n in args.only.split(",")]
        unknown = set(names) - set(sources["collections"])
        if unknown:
            sys.exit(f"unknown collection(s): {', '.join(sorted(unknown))}")

    state = load_state()
    report: dict[str, dict] = {}
    for name in names if args.retile else []:
        if sources["collections"][name]["kind"] != "layer":
            continue
        try:
            detail = retile(ctx, name)
            report[name] = {"status": "ok", "detail": detail}
        except Exception:  # noqa: BLE001 - report, go on
            report[name] = {"status": "error", "detail": traceback.format_exc()}
        print(f"     {name:24} {report[name]['status']}: "
              f"{report[name]['detail'].splitlines()[-1]}", flush=True)
    for name in [] if args.retile else names:
        # A source that is down fails only its own collection. The others
        # still run, and the report still gets written.
        try:
            probe = arcgis.probe(sources, name)
        except Exception as exc:  # noqa: BLE001 - report, do not abort
            report[name] = {"status": "error", "detail": f"probe failed: {exc!r}"}
            print(f"FAIL {name:24} probe failed: {exc}", flush=True)
            continue
        if probe.years is not None:
            due, why = decide_yearly(name, sources["collections"][name], probe,
                                     stac.years(ctx.catalog, name), state, ctx.now)
        else:
            due, why = decide(name, sources["collections"][name], probe,
                              stac.current(ctx.catalog, name), state, ctx.now)
        if args.force:
            due, why = True, f"forced; {why}"
        print(f"{'DUE ' if due else 'skip'} {name:24} {why}", flush=True)
        if not due or args.dry_run:
            report[name] = {"status": "due" if due else "skipped", "detail": why}
            continue
        report[name] = guarded(ctx, name, probe, state)
        print(f"     {name:24} {report[name]['status']}: "
              f"{report[name]['detail'].splitlines()[0]}", flush=True)

    for name in names if args.backfill and not args.dry_run else []:
        if history.editions(name) is None or report.get(name, {}).get("status") in ("style", "error"):
            continue
        result = guarded(ctx, name, None, state, run=refresh_history)
        if result["status"] != "ok" or name not in report:
            report[name] = result
        else:
            report[name]["detail"] += f"; {result['detail']}"
        print(f"     {name:24} backfill {result['status']}: "
              f"{result['detail'].splitlines()[-1]}", flush=True)

    if not args.dry_run:
        save_state(state)
        stac.stamp_catalog(ctx.catalog)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n")
    failed = [n for n, r in report.items() if r["status"] in ("style", "error")]
    for name in failed:
        print(f"\n--- {name} ({report[name]['status']})\n{report[name]['detail']}",
              file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
