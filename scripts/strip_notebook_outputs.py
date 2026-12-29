#!/usr/bin/env python3
"""Remove outputs and execution counts from every Jupyter notebook.

Keeps the notebook structure and source intact; only the generated results
(outputs, execution_count) are cleared. Re-running the notebook reproduces them.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", "docs", "node_modules", ".venv", "venv"}

changed = 0
total = 0
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP]
    for name in filenames:
        if not name.endswith(".ipynb"):
            continue
        path = os.path.join(dirpath, name)
        total += 1
        try:
            with open(path, encoding="utf-8") as fh:
                nb = json.load(fh)
        except (json.JSONDecodeError, OSError) as exc:
            print(f"skip (unreadable): {path} ({exc})", file=sys.stderr)
            continue
        modified = False
        for cell in nb.get("cells", []):
            if cell.get("cell_type") != "code":
                continue
            if cell.get("outputs"):
                cell["outputs"] = []
                modified = True
            if cell.get("execution_count") is not None:
                cell["execution_count"] = None
                modified = True
        if not modified:
            continue
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(nb, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        changed += 1

print(f"stripped outputs from {changed} of {total} notebooks.")