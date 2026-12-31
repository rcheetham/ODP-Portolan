#!/usr/bin/env python3
"""Upload staged COPC files in parts, and compare the bucket with the local file.

    AWS_PROFILE=source-coop python tools/lidar/upload.py C:/sandbox/odp-lidar/stage

tools/upload_data.py starts a file again from zero when the server refuses one
part. That does not work for a file of 100 GB. This script sends only that part
again. When it stops, the next run continues with the parts that are missing.

The server returns the MD5 of each part, and the script compares it with the
part it sent. The ETag of the finished object is the MD5 of these values. It
replaces an object that is different only with ``--replace``.
"""
from __future__ import annotations

import hashlib
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from publish import content_type_for, load_config, split_s3_uri  # noqa: E402

PART = 64 * 2 ** 20  # S3 permits 10,000 parts, so 640 GB
WORKERS = 4
TRIES = 12


def patient(call, what: str):
    """The result of ``call``. A server error or a lost connection waits and tries again."""
    for attempt in range(TRIES):
        try:
            return call()
        except Exception as exc:  # noqa: BLE001 - the last try raises
            code = getattr(exc, "response", {}).get("Error", {}).get("Code", "")
            if attempt == TRIES - 1 or code in ("AccessDenied", "NoSuchUpload", "404", "NoSuchKey"):
                raise
            print(f"  {what}: {str(exc)[-120:]}. Try {attempt + 2}", flush=True)
            time.sleep(min(300, 5 * 2 ** attempt))


def head(s3, bucket: str, key: str) -> dict | None:
    from botocore.exceptions import ClientError
    try:
        return patient(lambda: s3.head_object(Bucket=bucket, Key=key), "head")
    except ClientError as exc:
        if exc.response["Error"]["Code"] in ("404", "NoSuchKey"):
            return None
        raise


def same(found: dict, size: int, sums: list[str]) -> bool:
    whole = hashlib.md5(b"".join(bytes.fromhex(s) for s in sums)).hexdigest()
    return found["ContentLength"] == size and found["ETag"].strip('"') == f"{whole}-{len(sums)}"


def send(s3, path: Path, bucket: str, key: str, replace: bool) -> None:
    size, note = path.stat().st_size, path.with_name(path.name + ".upload")
    count = -(-size // PART)

    def read(n: int) -> bytes:
        with path.open("rb") as f:
            f.seek((n - 1) * PART)
            return f.read(PART)

    found = head(s3, bucket, key)
    if found:
        with ThreadPoolExecutor(WORKERS) as pool:
            sums = list(pool.map(lambda n: hashlib.md5(read(n)).hexdigest(), range(1, count + 1)))
        if same(found, size, sums):
            print(f"VERIFIED {key} {size}", flush=True)
            return
        if not replace:
            raise SystemExit(f"{key} is in the bucket and is different. It is not replaced")

    # Source Cooperative cannot list the parts of an upload, so a local note keeps them.
    # The first line is the upload. Each other line is a part that the server confirmed.
    done: dict[int, str] = {}
    lines = note.read_text().splitlines() if note.exists() else []
    if lines:
        ident = lines[0]
        done = {int(n): value for n, value in (x.split() for x in lines[1:] if len(x.split()) == 2)}
    else:
        ident = patient(lambda: s3.create_multipart_upload(
            Bucket=bucket, Key=key, ContentType=content_type_for(path)), "start")["UploadId"]
        note.write_text(ident + "\n")
    lock = threading.Lock()
    print(f"{key}: {size / 1e9:.1f} GB, {count} parts, {len(done)} already there", flush=True)
    start, sent = time.time(), [0]

    def one(n: int) -> str:
        data = read(n)
        want = hashlib.md5(data).hexdigest()
        if done.get(n) == want:
            return want

        def put() -> None:
            got = s3.upload_part(Bucket=bucket, Key=key, UploadId=ident, PartNumber=n, Body=data)
            if got["ETag"].strip('"') != want:
                raise OSError("the server has other bytes")

        patient(put, f"part {n}")
        with lock, note.open("a") as f:
            f.write(f"{n} {want}\n")
        sent[0] += len(data)
        if n % 50 == 0:
            print(f"  part {n}/{count}, {sent[0] * 8 / 1e6 / (time.time() - start):.0f} Mbps", flush=True)
        return want

    try:
        with ThreadPoolExecutor(WORKERS) as pool:
            sums = list(pool.map(one, range(1, count + 1)))
    except s3.exceptions.ClientError as exc:
        if exc.response["Error"]["Code"] == "NoSuchUpload":
            note.unlink()  # the server forgot the upload, so the next run starts again
        raise
    parts = {"Parts": [{"PartNumber": n, "ETag": f'"{s}"'} for n, s in enumerate(sums, 1)]}
    for attempt in range(TRIES):
        try:
            s3.complete_multipart_upload(Bucket=bucket, Key=key, UploadId=ident, MultipartUpload=parts)
        except Exception as exc:  # noqa: BLE001 - a large file can finish after the answer is lost
            print(f"  finish: {str(exc)[-120:]}", flush=True)
            time.sleep(30)
        found = head(s3, bucket, key)
        if found and same(found, size, sums):
            break
    if not found or not same(found, size, sums):
        raise SystemExit(f"{key}: the bucket does not have the same file")
    note.unlink()
    print(f"VERIFIED {key} {size}, {(time.time() - start) / 60:.0f} min", flush=True)


def main() -> int:
    import boto3
    from botocore.config import Config

    stage = Path(sys.argv[1])
    bucket, prefix = split_s3_uri(load_config()["write_prefix"])
    s3 = boto3.Session().client("s3", config=Config(
        s3={"addressing_style": "path"}, read_timeout=300, retries={"mode": "standard", "max_attempts": 3},
        request_checksum_calculation="when_required", response_checksum_validation="when_required"))
    for path in sorted(stage.rglob("*.copc.laz")):
        send(s3, path, bucket, f"{prefix}/{path.relative_to(stage).as_posix()}", "--replace" in sys.argv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
