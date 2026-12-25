#!/usr/bin/env python3
"""Convert one GTFS feed to one Parquet table per file.

A GTFS collection (``"mode": "gtfs"`` in ``tools/sources.json``) follows the
incubating GTFS convention (portolan-spec PR 334):

- Every ``.txt`` file of the feed becomes ``<table>.parquet``, with every
  column and every row. ``stops`` and ``shapes`` are GeoParquet points.
- The feed zip itself is the source asset ``<coll>.zip``.
- A new release replaces every table at once. The outgoing tables and zip
  are archived together under ``versions/<version>/``.

``member`` names an inner zip when the published zip nests feeds, as SEPTA's
``gtfs_public.zip`` nests ``google_bus.zip`` and ``google_rail.zip``.
"""
from __future__ import annotations

import csv
import hashlib
import io
import zipfile
from pathlib import Path

import duckdb

import extract as extractor

# Fields the GTFS reference types as numbers. A field is cast only when every
# non-empty value parses, so no value is lost. Dates and times stay text:
# GTFS times run past 24:00:00.
FLOAT = {"stop_lat", "stop_lon", "shape_pt_lat", "shape_pt_lon", "shape_dist_traveled",
         "price", "amount", "length", "min_width", "level_index"}
INTEGER = {"location_type", "wheelchair_boarding", "route_type", "route_sort_order",
           "direction_id", "wheelchair_accessible", "bikes_allowed", "stop_sequence",
           "pickup_type", "drop_off_type", "continuous_pickup", "continuous_drop_off",
           "timepoint", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
           "sunday", "exception_type", "transfer_type", "min_transfer_time",
           "shape_pt_sequence", "payment_method", "transfers", "transfer_duration",
           "headway_secs", "exact_times", "pathway_mode", "is_bidirectional",
           "traversal_time", "stair_count", "fare_media_type", "duration_limit",
           "duration_limit_type", "fare_transfer_type", "transfer_count", "rule_priority"}
POINTS = {"stops": ("stop_lon", "stop_lat"), "shapes": ("shape_pt_lon", "shape_pt_lat")}


def feed_zip(download: Path, member: str | None, out: Path) -> Path:
    """The feed itself: the downloaded zip, or the inner zip ``member`` of it."""
    if member:
        with zipfile.ZipFile(download) as outer:
            out.write_bytes(outer.read(member))
    else:
        out.write_bytes(download.read_bytes())
    return out


def files(feed: Path) -> dict[str, str]:
    """Each ``.txt`` member of the feed, by table name."""
    with zipfile.ZipFile(feed) as z:
        return {Path(n).stem: n for n in z.namelist() if n.lower().endswith(".txt")}


def content_hash(feed: Path) -> str:
    """A hash of the feed's file names and bytes.

    It ignores the zip's own timestamps, so a feed zipped again with the
    same files is not a new release.
    """
    digest = hashlib.sha256()
    with zipfile.ZipFile(feed) as z:
        for name in sorted(files(feed).values()):
            digest.update(name.encode() + b"\0" + hashlib.sha256(z.read(name)).digest())
    return "1220" + digest.hexdigest()


def feed_version(feed: Path) -> str | None:
    """``feed_version`` from ``feed_info.txt``, when the feed states one."""
    name = files(feed).get("feed_info")
    if not name:
        return None
    with zipfile.ZipFile(feed) as z:
        rows = list(csv.DictReader(io.TextIOWrapper(z.open(name), encoding="utf-8-sig")))
    return (rows[0].get("feed_version") or None) if rows else None


def convert(feed: Path, out_dir: Path) -> dict[str, Path]:
    """Write each table of ``feed`` to ``out_dir/<table>.parquet``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir = out_dir / "raw"
    raw_dir.mkdir(exist_ok=True)
    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial;")
    written = {}
    with zipfile.ZipFile(feed) as z:
        for table, name in sorted(files(feed).items()):
            src = raw_dir / f"{table}.txt"
            src.write_bytes(z.read(name))
            if not src.read_bytes().strip():
                raise RuntimeError(f"{name} is empty and has no header")
            con.execute(f"CREATE OR REPLACE TABLE t AS SELECT * FROM read_csv('{src.as_posix()}', "
                        "header = true, all_varchar = true, sample_size = -1)")
            cols = [r[0] for r in con.execute("DESCRIBE t").fetchall()]
            select = []
            for c in cols:
                kind = "DOUBLE" if c in FLOAT else "BIGINT" if c in INTEGER else None
                q = f'"{c}"'
                if kind and con.execute(f"SELECT count(*) FROM t WHERE nullif(trim({q}), '') IS NOT NULL "
                                        f"AND try_cast(trim({q}) AS {kind}) IS NULL").fetchone()[0] == 0:
                    select.append(f"try_cast(nullif(trim({q}), '') AS {kind}) AS {q}")
                else:
                    select.append(q)
            out = out_dir / f"{table}.parquet"
            if table in POINTS and set(POINTS[table]) <= set(cols):
                lon, lat = POINTS[table]
                staged = out_dir / f"{table}.unsorted.parquet"
                con.execute(f"COPY (SELECT *, CASE WHEN {lon} IS NOT NULL AND {lat} IS NOT NULL "
                            f"THEN ST_Point({lon}, {lat}) END AS geometry FROM "
                            f"(SELECT {', '.join(select)} FROM t)) TO '{staged.as_posix()}' (FORMAT parquet)")
                extractor.hilbert_sort(staged, out)
                staged.unlink()
            else:
                con.execute(f"COPY (SELECT {', '.join(select)} FROM t) TO '{out.as_posix()}' (FORMAT parquet)")
            src.unlink()
            written[table] = out
    raw_dir.rmdir()
    return written


def lines(tables: dict[str, Path], out: Path) -> Path:
    """One line per ``shape_id`` for the vector tiles, or the stops when the
    feed has no shapes. The tiles are a view. The tables keep every row."""
    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial;")
    if "shapes" in tables:
        query = (f"SELECT shape_id, ST_MakeLine(list(geometry ORDER BY shape_pt_sequence)) AS geometry "
                 f"FROM read_parquet('{tables['shapes'].as_posix()}') WHERE geometry IS NOT NULL "
                 "GROUP BY shape_id")
    else:
        query = (f"SELECT stop_id, stop_name, geometry FROM read_parquet('{tables['stops'].as_posix()}') "
                 "WHERE geometry IS NOT NULL")
    con.execute(f"COPY ({query}) TO '{out.as_posix()}' (FORMAT parquet)")
    return out


if __name__ == "__main__":  # a self-check on a two-file feed
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        feed = tmp / "feed.zip"
        with zipfile.ZipFile(feed, "w") as z:
            z.writestr("stops.txt", "stop_id,stop_name,stop_lat,stop_lon\n001,A,39.95,-75.16\n002,B,,\n")
            z.writestr("shapes.txt", "shape_id,shape_pt_lat,shape_pt_lon,shape_pt_sequence\n"
                                     "s,39.95,-75.16,1\ns,39.96,-75.15,2\n")
            z.writestr("feed_info.txt", "feed_publisher_name,feed_version\nX,v7\n")
        got = convert(feed, tmp / "out")
        con = duckdb.connect()
        stops = con.execute(f"SELECT stop_id, stop_lat FROM '{got['stops']}' ORDER BY stop_id").fetchall()
        assert stops == [("001", 39.95), ("002", None)], stops  # leading zeros kept, empty is null
        assert feed_version(feed) == "v7"
        assert con.execute(f"SELECT count(*) FROM '{lines(got, tmp / 'l.parquet')}'").fetchone()[0] == 1
        print("OK: gtfs conversion holds")
