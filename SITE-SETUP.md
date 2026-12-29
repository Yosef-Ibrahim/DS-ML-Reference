# Docs site (MkDocs Material + GitHub Pages)

The site files now live at the repo root:

| Path | Purpose |
|---|---|
| `mkdocs.yml` | Site config, Material theme, and the full navigation tree |
| `docs/` | Source pages for the site (mirrors the repo Markdown, plus `index.md` and the notebook copies) |
| `requirements.txt` | `mkdocs==1.6.1`, `mkdocs-material==9.5.49`, `mkdocs-jupyter==0.24.7` |
| `.github/workflows/deploy.yml` | Builds the site and publishes it to Pages on every push to `main` |

**Local build:** `pip install -r requirements.txt && mkdocs serve`

**One-time GitHub setting:** Settings → Pages → Source → **GitHub Actions**.
After that, every push to `main` republishes https://yosef-ibrahim.github.io/DS-ML-Reference/

> `docs/` is a copy, not the source of truth. When a root `.md` changes, copy it
> into the matching path under `docs/` in the same commit, or the site shows the old text.
