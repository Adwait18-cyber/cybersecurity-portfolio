import json
import pytest
from src.file_integrity_monitor import compare_to_baseline, save_baseline

def test_baseline_and_unchanged_file(tmp_path):
    root = tmp_path / "watched"
    root.mkdir()
    (root / "notes.txt").write_text("original", encoding="utf-8")
    manifest = root / ".fim-baseline.json"
    assert save_baseline(root, manifest) == 1
    assert compare_to_baseline(root, manifest) == {"added": [], "modified": [], "deleted": []}

def test_detects_added_modified_and_deleted_files(tmp_path):
    root = tmp_path / "watched"
    root.mkdir()
    (root / "keep.txt").write_text("before", encoding="utf-8")
    (root / "remove.txt").write_text("remove", encoding="utf-8")
    manifest = root / ".fim-baseline.json"
    save_baseline(root, manifest)
    (root / "keep.txt").write_text("after", encoding="utf-8")
    (root / "remove.txt").unlink()
    (root / "new.txt").write_text("new", encoding="utf-8")
    assert compare_to_baseline(root, manifest) == {"added": ["new.txt"], "modified": ["keep.txt"], "deleted": ["remove.txt"]}

def test_manifest_excluded_from_snapshot(tmp_path):
    root = tmp_path / "watched"
    root.mkdir()
    manifest = root / ".fim-baseline.json"
    (root / "data.txt").write_text("data", encoding="utf-8")
    save_baseline(root, manifest)
    assert list(json.loads(manifest.read_text())["files"]) == ["data.txt"]

def test_manifest_must_be_inside_root(tmp_path):
    root = tmp_path / "watched"
    root.mkdir()
    with pytest.raises(ValueError, match="inside"):
        save_baseline(root, tmp_path / "outside.json")

def test_rejects_unknown_version(tmp_path):
    root = tmp_path / "watched"
    root.mkdir()
    manifest = root / ".fim-baseline.json"
    manifest.write_text(json.dumps({"version": 99, "files": {}}))
    with pytest.raises(ValueError, match="Unsupported"):
        compare_to_baseline(root, manifest)