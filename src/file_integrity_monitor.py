"""Local SHA-256 file integrity monitor for defensive learning."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

CHUNK_SIZE = 1024 * 1024
VERSION = 1

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()

def build_snapshot(root: Path, manifest: Path) -> dict[str, str]:
    root = root.resolve()
    manifest = manifest.resolve()
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.resolve() == manifest:
            continue
        result[path.relative_to(root).as_posix()] = sha256_file(path)
    return result

def save_baseline(root: Path, manifest: Path) -> int:
    root = root.resolve()
    manifest = manifest.resolve()
    if not root.is_dir():
        raise ValueError(f"Not a directory: {root}")
    if not manifest.is_relative_to(root):
        raise ValueError("Manifest must be inside the monitored directory")
    snapshot = build_snapshot(root, manifest)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps({"version": VERSION, "files": snapshot}, indent=2) + "\n", encoding="utf-8")
    return len(snapshot)

def compare_to_baseline(root: Path, manifest: Path) -> dict[str, list[str]]:
    manifest = manifest.resolve()
    if not manifest.is_file():
        raise FileNotFoundError(f"Baseline not found: {manifest}")
    payload: Any = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or payload.get("version") != VERSION or not isinstance(payload.get("files"), dict):
        raise ValueError("Unsupported or invalid baseline format")
    old = payload["files"]
    current = build_snapshot(root, manifest)
    old_paths, new_paths = set(old), set(current)
    return {
        "added": sorted(new_paths - old_paths),
        "modified": sorted(p for p in new_paths & old_paths if current[p] != old[p]),
        "deleted": sorted(old_paths - new_paths),
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="Create or check a local SHA-256 baseline.")
    parser.add_argument("command", choices=("init", "check"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()
    root = args.directory.resolve()
    manifest = args.manifest.resolve() if args.manifest else root / ".fim-baseline.json"
    try:
        if args.command == "init":
            print(f"Baseline created: {save_baseline(root, manifest)} file(s).")
            return 0
        changes = compare_to_baseline(root, manifest)
        for category, paths in changes.items():
            print(f"{category.title()}: {len(paths)}")
            for item in paths:
                print(f"  - {item}")
        changed = any(changes.values())
        print("Integrity check: changes detected." if changed else "Integrity check: no changes detected.")
        return 1 if changed else 0
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    return 2

if __name__ == "__main__":
    raise SystemExit(main())