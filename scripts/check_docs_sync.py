#!/usr/bin/env python3
"""Fail if any file under docs/ differs from its source in the repo root.

The site is built from docs/, but the real source lives at the repo root.
When a root file changes and the copy under docs/ is forgotten, the site
still shows the old text. This script makes that a CI failure instead of a
silent drift.

Special case: docs/index.md is the site's home page and mirrors README.md.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")

# files that are allowed to exist only under docs/ (generated copies)
DOCS_ONLY = {"index.md"}

mismatches = []

for dirpath, _, filenames in os.walk(DOCS):
    for name in filenames:
        doc_path = os.path.join(dirpath, name)
        rel = os.path.relpath(doc_path, DOCS)
        # index.md mirrors README.md
        if rel == "index.md":
            src_path = os.path.join(ROOT, "README.md")
        else:
            src_path = os.path.join(ROOT, rel)
        if not os.path.exists(src_path):
            continue  # docs-only file, nothing to compare
        if open(doc_path, "rb").read() != open(src_path, "rb").read():
            mismatches.append(rel)

if mismatches:
    print("docs/ is out of sync with the repo root:", file=sys.stderr)
    for m in mismatches:
        print(f"  {m}", file=sys.stderr)
    print("\nCopy the changed root files into the matching docs/ paths and commit.", file=sys.stderr)
    sys.exit(1)

print("docs/ matches the repo root.")