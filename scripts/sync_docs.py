#!/usr/bin/env python3
"""Copy source files from the repo root into docs/ so the site stays current.

Run this after editing any root file that the site publishes:
    python scripts/sync_docs.py

It copies every root file that already has a counterpart under docs/ (so new
files are not auto-published), plus README.md -> docs/index.md. Files that
exist only under docs/ (generated notebooks, index.md extras) are left alone.
"""
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")

copied = 0
for dirpath, _, filenames in os.walk(DOCS):
    for name in filenames:
        doc_path = os.path.join(dirpath, name)
        rel = os.path.relpath(doc_path, DOCS)
        src_path = os.path.join(ROOT, "README.md") if rel == "index.md" else os.path.join(ROOT, rel)
        if not os.path.isfile(src_path):
            continue
        data = open(src_path, "rb").read()
        if data != open(doc_path, "rb").read():
            open(doc_path, "wb").write(data)
            copied += 1

print(f"synced {copied} file(s) from root to docs/.")
print("Run `python scripts/check_docs_sync.py` to confirm.")