"""Tests for organize.py using pytest tmp_path (no real folder is touched)."""
import json
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))

import organize  # noqa: E402


def make_source(tmp_path: Path) -> Path:
    src = tmp_path / "downloads"
    src.mkdir()
    for name in ["photo.jpg", "report.pdf", "data.csv", "archive.zip", "song.mp3", "notes.txt", "weird.xyz", ".hidden"]:
        (src / name).write_text("x", encoding="utf-8")
    return src


def test_classify_known_and_unknown():
    assert organize.classify(Path("a.JPG")) == "Images"
    assert organize.classify(Path("a.pdf")) == "Documents"
    assert organize.classify(Path("a.csv")) == "Spreadsheets"
    assert organize.classify(Path("a.xyz")) == "Other"


def test_plan_skips_hidden_and_dirs(tmp_path):
    src = make_source(tmp_path)
    (src / "subdir").mkdir()
    moves = organize.plan_moves(src, tmp_path / "organized")
    names = {Path(m["src"]).name for m in moves}
    assert ".hidden" not in names
    assert "subdir" not in names
    assert len(moves) == 7


def test_plan_does_not_touch_filesystem(tmp_path):
    src = make_source(tmp_path)
    before = sorted(p.name for p in src.iterdir())
    moves = organize.plan_moves(src, tmp_path / "organized")
    assert moves
    assert not (tmp_path / "organized").exists()
    assert sorted(p.name for p in src.iterdir()) == before


def test_apply_moves_and_manifest_then_undo_restores(tmp_path):
    src = make_source(tmp_path)
    dest = tmp_path / "organized"
    manifest = dest / "manifest.json"
    before = sorted(p.name for p in src.iterdir())

    moves = organize.plan_moves(src, dest)
    organize.apply_moves(moves, manifest)

    assert (dest / "Images" / "photo.jpg").exists()
    assert (dest / "Documents" / "report.pdf").exists()
    assert (dest / "Other" / "weird.xyz").exists()
    assert (dest / "Images" / ".hidden").exists() is False
    entries = json.loads(manifest.read_text(encoding="utf-8"))
    assert len(entries) == len(moves)

    restored = organize.undo(manifest)
    assert restored == len(moves)
    assert sorted(p.name for p in src.iterdir()) == before


def test_name_collision_gets_suffix(tmp_path):
    src = tmp_path / "downloads"
    src.mkdir()
    (src / "a.jpg").write_text("one", encoding="utf-8")
    (src / "a.png").write_text("two", encoding="utf-8")
    dest = tmp_path / "organized"
    (dest / "Images").mkdir(parents=True)
    (dest / "Images" / "a.jpg").write_text("existing", encoding="utf-8")

    moves = organize.plan_moves(src, dest)
    dst_names = sorted(Path(m["dst"]).name for m in moves)
    assert dst_names == ["a (1).jpg", "a.png"]


def test_idempotent_after_apply(tmp_path):
    src = make_source(tmp_path)
    dest = tmp_path / "organized"
    organize.apply_moves(organize.plan_moves(src, dest), dest / "manifest.json")
    assert organize.plan_moves(src, dest) == []


def test_undo_missing_manifest_file_is_skipped(tmp_path):
    src = tmp_path / "downloads"
    src.mkdir()
    f = src / "gone.txt"
    f.write_text("x", encoding="utf-8")
    dest = tmp_path / "organized" / "Documents"
    dest.mkdir(parents=True)
    manifest = tmp_path / "m.json"
    manifest.write_text(json.dumps([{"src": str(f), "dst": str(dest / "missing.txt")}]), encoding="utf-8")
    assert organize.undo(manifest) == 0
