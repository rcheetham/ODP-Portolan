#!/usr/bin/env python3
"""Merge the tiles of one year into one COPC file, without a copy of the points on disk.

The refresh never runs this. Run it in the container, after convert.py:

    python merge.py 2008 --out /out [--jobs 3]

COPC is an octree. Each node of the tree is a separate LAZ chunk. This script
cuts the city into square blocks and builds the nodes of each block in memory.
A node of the levels above the blocks takes one point from each cell of a grid,
and no cell crosses the edge of a block. So no block needs the points of another.

Noise, and points far above or below the city, go to the lower levels only. They
are alone in their cells, so the city from far away shows them before all else.

Each point goes to one node. The digest of the merged file must equal the sum of
the digests of the tiles. Points outside the cube of the tree are left out, and
``merged.json`` lists them.
"""
from __future__ import annotations

import argparse
import json
import math
import multiprocessing
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import copclib
import laspy
import numpy as np

from convert import mix, scan
from copc import Writer

SIDE = 131_072.0  # feet. 2 ** 17, so the edges of all nodes are whole feet
LOW = np.array([2_634_000.0, 182_000.0, -10_000.0])
GRID = 128  # cells along the edge of a node
LEAF = 100_000  # a node with fewer points keeps them all
DEEPEST = 14
HIGHEST = {"2008": 1000}  # feet. The surveyor put all points above 1,000 feet in class 10
OFFSET = np.array([2_700_000.0, 250_000.0, 0.0])


@np.errstate(over="ignore")
def digest(raw: np.ndarray, scale: float) -> int:
    """The same digest as ``scan`` in convert.py, for raw records of format 6."""
    p = laspy.PackedPointRecord(raw, laspy.PointFormat(6))
    h = np.zeros(len(raw), "u8")
    for v in (*(np.round((raw[a] * scale + o) * 1000) for a, o in zip("XYZ", OFFSET)), p["intensity"],
              p["return_number"], p["number_of_returns"], p["scan_direction_flag"], p["edge_of_flight_line"],
              p["classification"], p["synthetic"], p["key_point"], p["withheld"], p["overlap"],
              p["scanner_channel"], p["user_data"], p["point_source_id"], raw["gps_time"].view("i8"),
              p["scan_angle"]):
        h = mix(h, np.asarray(v).astype("i8").view("u8"))
    return int(h.sum(dtype="u8"))


def load(path: Path, box: tuple | None, scale: float) -> np.ndarray:
    """The raw records of a tile, on one scale and offset. ``box`` limits them to a block."""
    with laspy.CopcReader.open(path) as tile:
        if box:
            x, y, size = box
            points = tile.query(laspy.copc.Bounds(np.array([x - 1, y - 1]), np.array([x + size + 1, y + size + 1])))
        else:
            points = tile.query()
        raw = np.array(points.array)
        head = tile.header
    for i, axis in enumerate("XYZ"):
        raw[axis] = np.round((raw[axis] * head.scales[i] + head.offsets[i] - OFFSET[i]) / scale)
    return raw


def vector(data: bytes) -> copclib.VectorChar:
    return copclib.VectorChar(np.frombuffer(data, "i1"))  # the buffer must have signed bytes


def pack(raw: np.ndarray) -> bytes:
    raw = raw[np.argsort(raw["gps_time"], kind="stable")]  # points in time order compress better
    return np.asarray(copclib.CompressBytes(vector(raw.tobytes()), 6, 0)).tobytes()


def block(job: tuple) -> dict:
    bx, by, tiles, scale, block_level, highest = job
    size = SIDE / 2 ** block_level
    x0, y0 = LOW[0] + bx * size, LOW[1] + by * size
    parts = []
    for path in tiles:
        raw = load(path, (x0, y0, size), scale)
        # Whole numbers decide the block of a point, so each point is in one block only.
        gx = np.floor((raw["X"] * scale + OFFSET[0] - LOW[0]) / size + 1e-9).astype("i4")
        gy = np.floor((raw["Y"] * scale + OFFSET[1] - LOW[1]) / size + 1e-9).astype("i4")
        z = raw["Z"] * scale + OFFSET[2] - LOW[2]
        parts.append(raw[(gx == bx) & (gy == by) & (z >= 0) & (z < SIDE)])
    raw = np.concatenate(parts)
    del parts
    out = {"points": len(raw), "digest": 0, "nodes": [], "top": []}
    if not len(raw):
        return out
    out["digest"] = digest(raw, scale)
    p = laspy.PackedPointRecord(raw, laspy.PointFormat(6))
    out["returns"] = np.bincount(np.asarray(p["return_number"]), minlength=16)
    out["classes"] = np.bincount(np.asarray(p["classification"]), minlength=256)
    out["min"] = [float(raw[a].min() * scale + o) for a, o in zip("XYZ", OFFSET)]
    out["max"] = [float(raw[a].max() * scale + o) for a, o in zip("XYZ", OFFSET)]
    out["gps"] = [float(raw["gps_time"].min()), float(raw["gps_time"].max())]
    rng = np.random.default_rng(bx * 1000 + by)
    raw = raw[rng.permutation(len(raw))]  # the first point of a cell is then a random one
    pos = np.stack([(raw[a] * scale + o - l + 1e-9) for a, o, l in zip("XYZ", OFFSET, LOW)], 1).astype("f8")
    noise = np.isin(raw["classification"], (7, 18)) | (pos[:, 2] + LOW[2] > highest) | (pos[:, 2] + LOW[2] < -100)
    left = np.arange(len(raw))
    for level in range(DEEPEST + 1):
        if not len(left):
            break
        edge = SIDE / 2 ** level
        node = np.floor(pos[left] / edge).astype("i8")
        code = (node[:, 0] << 40) | (node[:, 1] << 20) | node[:, 2]
        keys, which, counts = np.unique(code, return_inverse=True, return_counts=True)
        whole = np.zeros(len(left), bool)
        if level >= block_level:
            whole = (counts <= LEAF)[which] if level < DEEPEST else np.ones(len(left), bool)
        rest = np.flatnonzero(~whole)
        take = whole.copy()
        bad = noise[left[rest]]
        clean = np.zeros(len(keys), bool)
        clean[which[rest[~bad]]] = True  # a node with noise only keeps one point, because its children need it
        rest = rest[~bad | ~clean[which[rest]]]
        if len(rest):
            cell = np.floor((pos[left[rest]] - node[rest] * edge) / (edge / GRID)).astype("i8").clip(0, GRID - 1)
            cell = (((which[rest] * GRID + cell[:, 0]) * GRID + cell[:, 1]) * GRID) + cell[:, 2]
            cell[~clean[which[rest]]] = (which[rest] * GRID ** 3)[~clean[which[rest]]]
            take[rest[np.unique(cell, return_index=True)[1]]] = True
        chosen, group = left[take], which[take]
        order = np.argsort(group, kind="stable")
        chosen, group = chosen[order], group[order]
        for part in np.split(np.arange(len(group)), np.flatnonzero(np.diff(group)) + 1):
            k = int(keys[group[part[0]]])
            key = (level, k >> 40, (k >> 20) & 0xFFFFF, k & 0xFFFFF)
            records = raw[chosen[part]]
            if level < block_level:
                out["top"].append((key, records))
            else:
                out["nodes"].append((key, len(records), pack(records)))
        left = left[~take]
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("year")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--block-level", type=int, default=6,
                        help="6 is blocks of 2,048 feet. 7 is 1,024 feet, for a year with many points")
    args = parser.parse_args()
    folder = args.out / f"year={args.year}"
    facts = [json.loads(p.read_text()) for p in sorted(folder.glob("*.json"))
             if p.name not in ("extents.json", "merged.json")]
    start, size = time.time(), SIDE / 2 ** args.block_level
    want = sum(f["digest"] for f in facts) % 2 ** 64
    total = sum(f["points"] for f in facts)
    with laspy.open(folder / f"{facts[0]['tile']}.copc.laz") as f:
        scale, wkt = float(f.header.scales[0]), f.header.parse_crs().to_wkt("WKT1_GDAL")
        encoding = f.header.global_encoding.value

    # Every tile, with the points that are outside the cube.
    blocks, lost, strays = {}, [], 0
    for f in facts:
        path = folder / f"{f['tile']}.copc.laz"
        lo, hi = np.array(f["min"]), np.array(f["max"])
        if (lo < LOW).any() or (hi >= LOW + SIDE).any():
            raw = load(path, None, scale)
            xyz = np.stack([raw[a] * scale + o for a, o in zip("XYZ", OFFSET)], 1)
            bad = ((xyz < LOW) | (xyz >= LOW + SIDE)).any(1)
            lost += [[f["tile"], *map(float, v)] for v in xyz[bad].round(3)]
            strays = (strays + digest(raw[bad], scale)) % 2 ** 64
            lo, hi = xyz[~bad].min(0), xyz[~bad].max(0)
        a, b = np.floor((lo - LOW) / size).astype(int), np.floor((hi - LOW) / size).astype(int)
        for x in range(max(a[0], 0), b[0] + 1):
            for y in range(max(a[1], 0), b[1] + 1):
                blocks.setdefault((x, y), []).append(path)
    jobs = [(x, y, t, scale, args.block_level, HIGHEST.get(args.year, 1300)) for (x, y), t in sorted(blocks.items())]
    print(f"{args.year}: {total:,} points, {len(jobs)} blocks, {len(lost)} points outside", flush=True)

    target = folder / "merged.part.copc.laz"
    writer = Writer(target, wkt=wkt, scale=scale, offset=OFFSET, center=LOW + SIDE / 2, half=SIDE / 2,
                    spacing=SIDE / GRID, page_level=args.block_level, encoding=encoding)
    top, sums, got, points = {}, {"returns": np.zeros(16, "i8"), "classes": np.zeros(256, "i8")}, 0, 0
    low, high, times = np.full(3, np.inf), np.full(3, -np.inf), [math.inf, -math.inf]
    # "spawn", because a forked worker hangs on the threads of the LAZ library.
    with ProcessPoolExecutor(args.jobs, mp_context=multiprocessing.get_context("spawn")) as pool:
        waiting = [pool.submit(block, j) for j in jobs]
        for done, job in enumerate(as_completed(waiting), 1):
            r = job.result()
            waiting[waiting.index(job)] = None  # free the memory of the chunks
            if r["points"]:
                for key, count, data in r["nodes"]:
                    writer.add(key, count, data)
                for key, records in r["top"]:
                    top.setdefault(key, []).append(records)
                points, got = points + r["points"], (got + r["digest"]) % 2 ** 64
                sums["returns"] += r["returns"]
                sums["classes"] += r["classes"]
                low, high = np.minimum(low, r["min"]), np.maximum(high, r["max"])
                times = [min(times[0], r["gps"][0]), max(times[1], r["gps"][1])]
            if done % 100 == 0 or done == len(jobs):
                print(f"{done}/{len(jobs)} blocks, {points:,} points, {(time.time() - start) / 60:.0f} min", flush=True)
    for key, records in sorted(top.items()):
        records = np.concatenate(records)
        writer.add(key, len(records), pack(records))
    today = time.gmtime()
    writer.close(low=low.tolist(), high=high.tolist(), gps=times, returns=[int(v) for v in sums["returns"][1:16]],
                 created=(today.tm_yday, today.tm_year))
    if points + len(lost) != total or (got + strays) % 2 ** 64 != want:
        raise SystemExit(f"the blocks lost points: {points} and {len(lost)} outside, of {total}")
    back = scan(target)  # read the finished file again, as any reader does
    if (back["points"], back["digest"]) != (points, got):
        raise SystemExit("the finished file does not match the blocks")
    final = folder / "merged.copc.laz"
    target.replace(final)
    (folder / "merged.json").write_text(json.dumps({
        "year": args.year, "points": points, "digest": got, "nodes": len(writer.nodes), "outside": lost,
        "size": final.stat().st_size, "min": low.tolist(), "max": high.tolist(), "gps": times,
        "classes": {str(i): int(v) for i, v in enumerate(sums["classes"]) if v}}))
    print(f"done: {points:,} points, {len(writer.nodes)} nodes, {final.stat().st_size / 1e9:.2f} GB, "
          f"{(time.time() - start) / 60:.0f} min", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
