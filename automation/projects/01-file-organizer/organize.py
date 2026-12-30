"""File Organizer CLI — sorts files into category folders safely.

Safety defaults:
  * dry-run by default (nothing moves without --apply)
  * skips hidden files and the destination folder
  * never overwrites: name collisions get a numeric suffix
  * --apply writes a manifest JSON so --undo can restore every move

Examples:
  python organize.py --source ~/Downloads                 # preview
  python organize.py --source ~/Downloads --apply         # move files
  python organize.py --undo --manifest <path>/manifest.json
  python organize.py --demo                               # self-contained demo
"""
from __future__ import annotations

import argparse
import json
import logging
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".heic"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf", ".ppt", ".pptx"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods", ".tsv"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".m4a", ".ogg"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".sql", ".json", ".yaml", ".yml", ".sh", ".ipynb"},
    "Installers": {".exe", ".msi", ".dmg", ".deb", ".apk"},
}


def classify(path: Path) -> str:
    """Return the category folder name for a file."""
    suffix = path.suffix.lower()
    for category, suffixes in CATEGORIES.items():
        if suffix in suffixes:
            return category
    return "Other"


def unique_destination(dest_dir: Path, name: str, taken: set[Path] | None = None) -> Path:
    """Return a non-existing destination path, adding ' (1)', ' (2)' ... if needed."""
    taken = taken or set()
    candidate = dest_dir / name
    stem, suffix = Path(name).stem, Path(name).suffix
    counter = 1
    while candidate.exists() or candidate in taken:
        candidate = dest_dir / f"{stem} ({counter}){suffix}"
        counter += 1
    return candidate


def plan_moves(source: Path, dest: Path) -> list[dict]:
    """Build the list of moves without touching the filesystem."""
    source, dest = source.resolve(), dest.resolve()
    moves: list[dict] = []
    taken: set[Path] = set()
    for item in sorted(source.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue
        if dest in item.parents or item.resolve() == dest:
            continue
        target_dir = dest / classify(item)
        target = unique_destination(target_dir, item.name, taken)
        taken.add(target)
        moves.append({"src": str(item), "dst": str(target), "category": target_dir.name})
    return moves


def apply_moves(moves: list[dict], manifest_path: Path) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    done: list[dict] = []
    for move in moves:
        src, dst = Path(move["src"]), Path(move["dst"])
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        done.append({**move, "moved_at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
        logging.info("moved %s -> %s", src.name, dst.relative_to(dst.parents[1]) if len(dst.parents) > 1 else dst)
    manifest_path.write_text(json.dumps(done, indent=2, ensure_ascii=False), encoding="utf-8")
    logging.info("wrote manifest with %d move(s): %s", len(done), manifest_path)


def undo(manifest_path: Path) -> int:
    entries = json.loads(manifest_path.read_text(encoding="utf-8"))
    restored = 0
    for entry in reversed(entries):
        src, dst = Path(entry["src"]), Path(entry["dst"])
        if not dst.exists():
            logging.warning("skip undo, missing: %s", dst)
            continue
        if src.exists():
            logging.warning("skip undo, original exists: %s", src)
            continue
        src.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(dst), str(src))
        restored += 1
        logging.info("restored %s", src)
    return restored


def run_demo() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = root / "downloads"
        source.mkdir()
        for name in ["photo.JPG", "report.pdf", "budget.xlsx", "notes.txt", "archive.zip", "song.mp3", "photo (copy).JPG", "mystery.xyz", ".hidden"]:
            (source / name).write_text("demo", encoding="utf-8")
        dest = root / "organized"

        print("== DRY RUN ==")
        moves = plan_moves(source, dest)
        for m in moves:
            print(f"  {Path(m['src']).name:20s} -> {m['category']}/")
        if not moves:
            print("nothing to do")
            return 1

        print("\n== APPLY ==")
        manifest = dest / "manifest.json"
        apply_moves(moves, manifest)
        print("files left in source:", sorted(p.name for p in source.iterdir()))
        print("organized tree:", sorted(str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file()))

        print("\n== UNDO ==")
        restored = undo(manifest)
        print(f"restored {restored} file(s); files in source:", sorted(p.name for p in source.iterdir()))

        print("\n== IDEMPOTENCY ==")
        moves_again = plan_moves(source, dest)
        print(f"second plan after undo: {len(moves_again)} move(s) (expected {len(moves)})")
    return 0


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%H:%M:%S",
        stream=sys.stdout,
    )
    parser = argparse.ArgumentParser(description="Organize files into category folders (dry-run by default).")
    parser.add_argument("--source", type=Path, help="folder with files to organize")
    parser.add_argument("--dest", type=Path, help="destination root (default: <source>/organized)")
    parser.add_argument("--apply", action="store_true", help="actually move files")
    parser.add_argument("--manifest", type=Path, help="manifest path for apply/undo")
    parser.add_argument("--undo", action="store_true", help="restore files using a manifest")
    parser.add_argument("--demo", action="store_true", help="run a self-contained demo in a temp folder")
    args = parser.parse_args(argv)

    if args.demo:
        return run_demo()

    if args.undo:
        if not args.manifest:
            parser.error("--undo needs --manifest")
        restored = undo(args.manifest)
        print(f"restored {restored} file(s)")
        return 0

    if not args.source:
        parser.error("--source is required (or use --demo / --undo)")
    source = args.source.expanduser()
    if not source.is_dir():
        logging.error("source folder not found: %s", source)
        return 1
    dest = (args.dest or source / "organized").expanduser()
    manifest = args.manifest or dest / "manifest.json"

    moves = plan_moves(source, dest)
    if not moves:
        logging.info("nothing to organize in %s", source)
        return 0

    if not args.apply:
        for m in moves:
            logging.info("[dry-run] %s -> %s", Path(m["src"]).name, Path(m["dst"]).relative_to(dest))
        logging.info("dry-run: %d file(s) would move. Re-run with --apply to move them.", len(moves))
        return 0

    apply_moves(moves, manifest)
    logging.info("done: moved %d file(s)", len(moves))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
