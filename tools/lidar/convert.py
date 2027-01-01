#!/usr/bin/env python3
"""Convert one year of the City's LiDAR tiles from PASDA to COPC.

This is a one-time job that runs on a PC, in the container of the Dockerfile
beside it. The refresh never runs it. For each source tile, it:

1. downloads the tile and unzips it
2. writes a COPC file with PDAL, with every value of each point
3. reads both files and compares all points
4. writes ``<tile>.json`` beside the COPC file, with the facts for the index

A tile that has its JSON file is done, so a second run continues the first.

    python convert.py 2008 --heads heads.json --out /out [--jobs 3] [--only Tile000001]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import struct
import subprocess
import tempfile
import threading
import time
import traceback
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import laspy
import numpy as np

HOST = "https://www.pasda.psu.edu"
CRS = {"2008": "EPSG:2272+6360", "2010": "EPSG:2272+6360", "2015": "EPSG:2272+6360",
       "2018": "EPSG:2272+6360", "2022": "EPSG:6565+6360", "2025": "EPSG:6565+6360"}
BYTES_PER_POINT = 75  # the peak memory of PDAL, measured
BUDGET = 5_500_000_000
PRIME = np.uint64(0x9E3779B97F4A7C15)

room = threading.Condition()
used = 0


@np.errstate(over="ignore")
def mix(h, v):
    h = (h ^ v) * PRIME
    return h ^ (h >> np.uint64(29))


@np.errstate(over="ignore")
def scan(path: Path) -> dict:
    """The number of points, a digest that does not depend on their order, and the counts by class."""
    total, digest = 0, np.uint64(0)
    classes, returns = np.zeros(256, "i8"), np.zeros(16, "i8")
    low, high, heights = np.full(3, np.inf), np.full(3, -np.inf), np.zeros(70000, "i8")
    times = [np.inf, -np.inf]
    with laspy.open(path) as reader:
        head = reader.header
        old = head.point_format.id < 6
        for c in reader.chunk_iterator(2_000_000):
            n = len(c)
            none = np.zeros(n, "i8")
            code, overlap = np.asarray(c.classification).astype("i8"), none if old else np.asarray(c.overlap)
            if old:  # PDAL writes class 12 of an old format as the overlap flag
                overlap = (code == 12).astype("i8")
                code = np.where(code == 12, 0, code)
            xyz = [np.asarray(v) * s + o for v, s, o in zip((c.X, c.Y, c.Z), head.scales, head.offsets)]
            angle = np.round(np.asarray(c.scan_angle_rank, "f8") / 0.006) if old else c.scan_angle
            h = np.zeros(n, "u8")
            for v in (*(np.round(v * 1000) for v in xyz), c.intensity, c.return_number, c.number_of_returns,
                      c.scan_direction_flag, c.edge_of_flight_line, code, c.synthetic, c.key_point, c.withheld,
                      overlap, none if old else c.scanner_channel, c.user_data, c.point_source_id,
                      np.asarray(c.gps_time).view("i8"), angle):
                h = mix(h, np.asarray(v).astype("i8").view("u8"))
            digest = digest + h.sum(dtype="u8")
            total += n
            classes += np.bincount(np.asarray(c.classification) if old else code, minlength=256)
            returns += np.bincount(np.asarray(c.return_number), minlength=16)
            low = np.minimum(low, [v.min() for v in xyz])
            high = np.maximum(high, [v.max() for v in xyz])
            g = np.asarray(c.gps_time)
            times = [min(times[0], float(g.min())), max(times[1], float(g.max()))]
    return {"points": total, "digest": int(digest), "min": low.tolist(), "max": high.tolist(), "gps": times,
            "classes": {str(i): int(k) for i, k in enumerate(classes) if k},
            "returns": {str(i): int(k) for i, k in enumerate(returns) if k}}


def fetch(url: str, out: Path, size: int) -> None:
    for attempt in range(5):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=120) as reply, out.open("wb") as f:
                shutil.copyfileobj(reply, f, 1 << 20)
            if out.stat().st_size == size:
                return
            print(f"{out.name}: {out.stat().st_size} of {size} bytes", flush=True)
        except OSError as exc:
            print(f"{out.name}: {exc}", flush=True)
        time.sleep(20 * (attempt + 1))
    raise RuntimeError(f"{url}: no complete download")


def salvage(las: Path) -> int:
    """Set the point count of a LAS 1.4 file to the points that a cut file still has. Returns the count."""
    with las.open("r+b") as f:
        head = f.read(375)
        start, record = struct.unpack("<I", head[96:100])[0], struct.unpack("<H", head[105:107])[0]
        if head[24:26] != b"\x01\x04":
            raise RuntimeError("only LAS 1.4 can be salvaged")
        count = (las.stat().st_size - start) // record
        f.truncate(start + count * record)
        f.seek(235)
        f.write(struct.pack("<QI", 0, 0))  # the extra records were after the points, so they are lost
        f.write(struct.pack("<Q", count))
    return count


def convert(year: str, tile: dict, out: Path, short: bool = False) -> dict:
    global used
    name = Path(tile["n"]).stem
    final, facts = out / f"{name}.copc.laz", out / f"{name}.json"
    need = min(tile["pts"] * BYTES_PER_POINT, BUDGET)
    start = time.time()
    with tempfile.TemporaryDirectory(dir="/work") as tmp:
        work = Path(tmp)
        source = work / tile["n"]
        fetch(HOST + tile["u"], source, tile["size"])
        got = time.time()
        las = source
        if source.suffix.lower() == ".zip":
            las = work / "source.las"
            with zipfile.ZipFile(source) as z, z.open(tile["member"]) as i, las.open("wb") as o:
                shutil.copyfileobj(i, o, 1 << 20)  # the read checks the CRC of the ZIP
            source.unlink()
        want = tile["pts"]
        if short and las.stat().st_size < tile["off"] + want * tile["rec"]:
            want = salvage(las)
        made = work / f"{name}.copc.laz"
        with room:
            room.wait_for(lambda: used + need <= BUDGET)
            used += need
        try:
            subprocess.run(["pdal", "translate", str(las), str(made), f"--readers.las.override_srs={CRS[year]}",
                            "--writers.copc.forward=all"], check=True, capture_output=True, text=True)
        except subprocess.CalledProcessError as exc:
            raise RuntimeError(f"pdal: {exc.stderr[-800:]}") from None
        finally:
            with room:
                used -= need
                room.notify_all()
        a, b = scan(las), scan(made)
        if (a["points"], a["digest"]) != (b["points"], b["digest"]) or a["points"] != want:
            raise RuntimeError(f"the points differ: {a['points']} and {b['points']} of {want}")
        b["classes"] = a["classes"]
        digest = hashlib.sha256(made.read_bytes()).hexdigest()
        partial = final.with_suffix(".part")
        shutil.copyfile(made, partial)
        partial.replace(final)
        b.update(tile=name, year=year, source=HOST + tile["u"], source_size=tile["size"],
                 size=final.stat().st_size, sha256=digest, crs=CRS[year],
                 seconds=[round(got - start), round(time.time() - got)])
        if want != tile["pts"]:
            b["missing"] = tile["pts"] - want  # the source file ends too early
        facts.write_text(json.dumps(b))
    return b


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("year", choices=CRS)
    parser.add_argument("--heads", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--salvage", action="store_true",
                        help="keep the points of a source file that ends too early. Use it only for a known fault")
    args = parser.parse_args()
    out = args.out / f"year={args.year}"
    out.mkdir(parents=True, exist_ok=True)
    tiles = json.loads(args.heads.read_text())[args.year]
    if args.only:
        tiles = [t for t in tiles if Path(t["n"]).stem in args.only]
    todo = [t for t in tiles if not (out / f"{Path(t['n']).stem}.json").exists()]
    print(f"{args.year}: {len(tiles)} tiles, {len(todo)} to do", flush=True)
    failed, start = [], time.time()
    with ThreadPoolExecutor(args.jobs) as pool:
        jobs = {pool.submit(convert, args.year, t, out, args.salvage): t for t in todo}
        for done, job in enumerate(as_completed(jobs), 1):
            name = jobs[job]["n"]
            try:
                b = job.result()
                if done % 20 == 0 or done == len(todo) or args.only:
                    print(f"{done}/{len(todo)} {name} {b['points']:,} points {b['size'] / 1e6:.0f} MB "
                          f"{b['seconds']} s, {(time.time() - start) / 60:.0f} min", flush=True)
            except Exception:  # noqa: BLE001 - the other tiles continue
                failed.append(name)
                print(f"FAIL {name}: {traceback.format_exc(limit=2)[-1200:]}", flush=True)
    print(f"done, {len(failed)} failed {failed}", flush=True)
    return bool(failed)


if __name__ == "__main__":
    raise SystemExit(main())
