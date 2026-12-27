#!/usr/bin/env python3
"""Delete archived versions that no collection links, as listed in tools/prune.txt.

Each line of prune.txt is a bucket key under the catalog prefix, such as
``public_safety/crime_incidents/versions/2006/2026-12-17.parquet``. The script
refuses a key that is not under a ``versions/`` folder, and a key that a
``collection.json`` still links.

A line that ends with ``/``, such as ``boundaries/historic_wards_2003/``, is a
retired collection. The script deletes every object under it. It refuses the
line unless it is ``<topic>/<collection>/`` and the folder is gone from the
catalog in git. Without ``--confirm`` it only prints the plan.

The Prune archives workflow runs it. Empty prune.txt after a run.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publish import ROOT, aws_session, load_config, s3_client, split_s3_uri  # noqa: E402

LIST = ROOT / "tools" / "prune.txt"


def keys(path: Path = LIST) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]


def refusals(wanted: list[str], catalog: Path) -> list[str]:
    """Each key the script must not delete, with the reason."""
    linked = "\n".join(p.read_text(encoding="utf-8") for p in catalog.glob("**/collection.json"))
    folders = [k for k in wanted if k.endswith("/")]
    files = [k for k in wanted if not k.endswith("/")]
    bad = [f"{k}: not under a versions/ folder" for k in files if "/versions/" not in f"/{k}"]
    bad += [f"{k}: a collection.json still links it" for k in files if f"/{k}\"" in linked]
    bad += [f"{k}: not <topic>/<collection>/" for k in folders if len(k.strip("/").split("/")) != 2]
    bad += [f"{k}: the collection is still in the catalog" for k in folders if (catalog / k).exists()]
    return bad


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--confirm", action="store_true", help="delete; without it, print the plan")
    args = parser.parse_args()
    config = load_config()
    wanted = keys()
    bad = refusals(wanted, ROOT / config["publish_dir"])
    if bad:
        sys.exit("refused:\n" + "\n".join(bad))
    bucket, prefix = split_s3_uri(config["write_prefix"])
    full = [f"{prefix}/{k}" if prefix else k for k in wanted]
    client = s3_client(aws_session(config)) if args.confirm or any(k.endswith("/") for k in full) else None
    expanded = []
    for key in full:
        if not key.endswith("/"):
            expanded.append(key)
            continue
        pages = client.get_paginator("list_objects_v2").paginate(Bucket=bucket, Prefix=key)
        expanded += [o["Key"] for page in pages for o in page.get("Contents", [])]
    full = expanded
    print(f"{len(full)} key(s) in s3://{bucket}/{prefix}")
    if not args.confirm:
        print("\n".join(full))
        return 0
    for key in full:
        client.delete_object(Bucket=bucket, Key=key)
        print(f"deleted {key}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
