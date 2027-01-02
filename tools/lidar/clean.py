#!/usr/bin/env python3
"""Move the false returns of one year to the lower levels of its COPC file.

The refresh never runs this. Run it in the container, after merge.py:

    python clean.py 2010 --out /out --classes 13
    python clean.py 2018 --out /out --block-level 7 --mixed 12

A class can have real points and false returns. ``--mixed`` names such a class. The
script then moves only its points that are far above or far below the ground of their
place.

merge.py does this for noise (classes 7 and 18). Some years have more classes of
false returns, and they hide the city in a view from far away. This script moves the
points of these classes from the levels above the blocks to the lowest node at their
place. It copies all other nodes without a change. It loses no point, and the
digest of the new file must equal the digest in ``merged.json``.
"""
from __future__ import annotations

import argparse
import json
import struct
from pathlib import Path

import copclib
import laspy
import numpy as np

from convert import scan
from copc import Writer
from merge import DEEPEST, GRID, LOW, OFFSET, SIDE, pack, vector

CELL = 2000  # feet


def tree(path: Path) -> dict[tuple, tuple[int, int, int]]:
    """The place, the size and the number of points of each node."""
    nodes = {}
    with path.open("rb") as f:
        f.seek(375 + 54 + 40)  # the COPC info is the first VLR
        pages = [struct.unpack("<2Q", f.read(16))]
        while pages:
            place, size = pages.pop()
            f.seek(place)
            for *key, at, length, count in struct.iter_unpack("<4iQ2i", f.read(size)):
                if count < 0:
                    pages.append((at, length))
                else:
                    nodes[tuple(key)] = (at, length, count)
    return nodes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("year")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--classes", type=int, nargs="*", default=[], help="classes of false returns")
    parser.add_argument("--mixed", type=int, nargs="*", default=[], help="classes with some false returns")
    parser.add_argument("--above", type=float, default=150, help="feet above the middle ground, for --mixed")
    parser.add_argument("--below", type=float, default=50, help="feet below the lowest ground, for --mixed")
    parser.add_argument("--block-level", type=int, default=6, help="the value that merge.py used")
    args = parser.parse_args()
    folder = args.out / f"year={args.year}"
    source, target = folder / "merged.copc.laz", folder / "clean.part.copc.laz"
    facts = json.loads((folder / "merged.json").read_text())
    nodes = tree(source)
    with laspy.open(source) as f:
        head = f.header
        scale, wkt, encoding = float(head.scales[0]), head.parse_crs().to_wkt("WKT1_GDAL"), head.global_encoding.value
        returns = [int(v) for v in head.number_of_points_by_return]
        created = (head.creation_date.timetuple().tm_yday, head.creation_date.year)
    changed, moved = {}, 0
    with source.open("rb") as f:
        def read(key: tuple) -> np.ndarray:
            at, length, count = nodes[key]
            f.seek(at)
            data = np.asarray(copclib.DecompressBytes(vector(f.read(length)), 6, 0, count)).tobytes()
            return np.frombuffer(data, laspy.PointFormat(6).dtype()).copy()

        cells: dict[tuple, list] = {}  # the ground height of each square of CELL feet
        for key in (k for k in nodes if k[0] < args.block_level and args.mixed):
            raw = read(key)
            raw = raw[raw["classification"] == 2]
            x, y = (((raw[a] * scale + o) // CELL).astype(int) for a, o in zip("XY", OFFSET))
            for cell in set(zip(x.tolist(), y.tolist())):
                cells.setdefault(cell, []).append(raw["Z"][(x == cell[0]) & (y == cell[1])] * scale + OFFSET[2])
        heights = {cell: np.concatenate(z) for cell, z in cells.items()}
        # One wrong ground point must not set the limit, so the low limit uses a percentile.
        limits = {cell: (np.percentile(z, 0.5) - args.below, np.median(z) + args.above)
                  for cell, z in heights.items()}
        usual = tuple(np.median(list(limits.values()), axis=0)) if limits else (0.0, 0.0)

        def stray(raw: np.ndarray) -> np.ndarray:
            found = np.isin(raw["classification"], args.mixed)
            at = np.flatnonzero(found)
            if not len(at):
                return found
            x, y = (((raw[a][at] * scale + o) // CELL).astype(int) for a, o in zip("XY", OFFSET))
            places, which = np.unique(np.stack([x, y], axis=1), axis=0, return_inverse=True)
            limit = np.array([limits.get(tuple(c), usual) for c in places.tolist()])[which.ravel()]
            z = raw["Z"][at] * scale + OFFSET[2]
            found[at] = (z < limit[:, 0]) | (z > limit[:, 1])
            return found

        extra = {}
        for key in sorted(k for k in nodes if k[0] < args.block_level):
            raw = read(key)
            keep = np.ones(len(raw), bool)
            false = np.isin(raw["classification"], args.classes) | stray(raw)
            if false.all():
                continue  # this node is high above the city, and its children need it
            for i in np.flatnonzero(false):
                place = [raw[a][i] * scale + o - low + 1e-9 for a, o, low in zip("XYZ", OFFSET, LOW)]
                for level in range(DEEPEST, key[0], -1):
                    lower = (level, *(int(v // (SIDE / 2 ** level)) for v in place))
                    if lower in nodes:
                        extra.setdefault(lower, []).append(raw[i:i + 1])
                        keep[i] = False
                        break
            if not keep.all():
                changed[key] = raw[keep]
                moved += int((~keep).sum())
        for key, points in extra.items():
            changed[key] = np.concatenate([changed[key] if key in changed else read(key), *points])
        print(f"{args.year}: {moved:,} points move, {len(changed)} of {len(nodes)} nodes change", flush=True)

        writer = Writer(target, wkt=wkt, scale=scale, offset=OFFSET, center=LOW + SIDE / 2, half=SIDE / 2,
                        spacing=SIDE / GRID, page_level=args.block_level, encoding=encoding)
        for key in sorted(nodes, key=lambda k: nodes[k][0]):  # in the order of the file
            if key in changed:
                writer.add(key, len(changed[key]), pack(changed[key]))
            else:
                at, length, count = nodes[key]
                f.seek(at)
                writer.add(key, count, f.read(length))
    writer.close(low=facts["min"], high=facts["max"], gps=facts["gps"], returns=returns, created=created)
    back = scan(target)  # read the finished file again, as any reader does
    if any(back[k] != facts[k] for k in ("points", "digest", "classes")):
        raise SystemExit("the new file does not have the points of the old file")
    target.replace(source)
    facts["size"] = source.stat().st_size
    (folder / "merged.json").write_text(json.dumps(facts))
    print(f"done: {back['points']:,} points, {facts['size']} bytes", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
