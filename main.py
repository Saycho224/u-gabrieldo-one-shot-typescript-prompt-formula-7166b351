#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula entry.

Copies the prompt formula in entry.txt (same directory as this script)
to $MAKEFUN_OUTPUT_DIR/entry.txt and verifies the copy byte for byte.
Standard library only; no network, no secrets, no side effects beyond
the single output file.
"""

import hashlib
import os
import sys
from pathlib import Path

SOURCE_NAME = "entry.txt"
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_source() -> bytes:
    source_path = Path(__file__).resolve().parent / SOURCE_NAME
    try:
        data = source_path.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source_path}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    if not data.strip():
        print("error: entry.txt is empty or whitespace only", file=sys.stderr)
        raise SystemExit(1)
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        raise SystemExit(1)
    if len(data.decode("utf-8")) > 1000:
        print("error: entry.txt exceeds the 1000-character gate", file=sys.stderr)
        raise SystemExit(1)
    return data


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(out_dir) / OUTPUT_NAME


def main() -> int:
    payload = load_source()
    expected = sha256_hex(payload)

    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(payload)

    written = dest.read_bytes()
    if sha256_hex(written) != expected:
        print("error: sha256 mismatch after write", file=sys.stderr)
        return 1
    if written != payload:
        print("error: output differs from source", file=sys.stderr)
        return 1

    print(f"wrote {dest} ({len(payload)} bytes, sha256 {expected})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
