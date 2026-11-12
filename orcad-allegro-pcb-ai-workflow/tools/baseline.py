"""Record and compare the exact files selected for an engineering review."""

import argparse
import hashlib
import json
from pathlib import Path
import sys


def resolve_input(root, name):
    rel = Path(name)
    if rel.is_absolute() or rel.anchor or ".." in rel.parts or not rel.parts:
        raise ValueError(f"Expected a relative input path: {name!r}")
    file = (root / rel).resolve()
    if file == root or not file.is_relative_to(root):
        raise ValueError(f"Input escapes the project directory: {name!r}")
    return file


def fingerprint(file):
    digest = hashlib.sha256()
    size = 0
    with file.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    return {"size": size, "sha256": digest.hexdigest()}


def run(args):
    root = Path(args.root).resolve(strict=True)
    manifest = Path(args.manifest)
    if not root.is_dir():
        raise ValueError("Project root must be a directory")
    if args.operation == "snapshot":
        records = {}
        seen = set()
        for name in args.files:
            file = resolve_input(root, name)
            if file in seen:
                raise ValueError(f"Duplicate input: {name!r}")
            if not file.is_file():
                raise ValueError(f"Input is not a regular file: {name!r}")
            seen.add(file)
            records[Path(name).as_posix()] = fingerprint(file)
        body = json.dumps({"schema": 1, "files": records}, ensure_ascii=False, indent=2, sort_keys=True)
        with manifest.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(body + "\n")
        print(f"SNAPSHOT: {len(records)} file(s)")
        return 0

    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != 1:
        raise ValueError("Unsupported manifest schema")
    records = data.get("files")
    if not isinstance(records, dict) or not records:
        raise ValueError("Manifest must list at least one input")
    changed = False
    for name, expected in records.items():
        file = resolve_input(root, name)
        if not isinstance(expected, dict) or type(expected.get("size")) is not int:
            raise ValueError(f"Invalid fingerprint: {name!r}")
        sha = expected.get("sha256")
        if expected["size"] < 0 or not isinstance(sha, str) or len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
            raise ValueError(f"Invalid fingerprint: {name!r}")
        if not file.is_file():
            print(f"MISSING: {name}")
            changed = True
        elif fingerprint(file) != expected:
            print(f"CHANGED: {name}")
            changed = True
    if not changed:
        print(f"MATCH: {len(records)} file(s)")
    return int(changed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="operation", required=True)
    for operation in ("snapshot", "verify"):
        command = sub.add_parser(operation)
        command.add_argument("root", help="Local project or evidence directory")
        command.add_argument("manifest", help="Path to the JSON manifest")
        if operation == "snapshot":
            command.add_argument("files", nargs="+", help="Relative file paths to include")
    try:
        return run(parser.parse_args())
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
