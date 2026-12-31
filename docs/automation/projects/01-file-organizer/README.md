# 01 — File Organizer CLI

> **📍 You are here:** Home → 🟧 Automation → Projects → 01 — File Organizer CLI  
> **🔙 Before you:** [Projects index](../README.md) · start with [Automation Roadmap](../../Automation_Roadmap.md)  
> **▶️ Next step:** [02 — Price Tracker](../02-price-tracker/README.md)


| | |
|---|---|
| **Track** | 🟧 Automation |
| **Automates** | sorting a messy folder (Downloads) into type folders — safely, with preview, manifest, and undo |
| **Skills** | pathlib, shutil, argparse CLI, logging, dry-run, manifest/undo, pytest |
| **Difficulty** | ⭐ |
| **Time** | 1–2 days |
| **Roadmap modules** | [01](../../Automation_Roadmap.md#01--mindset--the-automation-workflow) · [02](../../Automation_Roadmap.md#02--python-for-automation) · [03](../../Automation_Roadmap.md#03--files--batch-processing) · [08](../../Automation_Roadmap.md#08--reliability-testing--secrets) |

---

## 0. Tracks, roles & prerequisites

**Role:** 🟧 automation engineer

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Python basics (functions, loops, modules) | [Automate the Boring Stuff — ch. 1–2](https://automatetheboringstuff.com/3e/) | the script is plain Python + stdlib |
| `pathlib`, file ops | [pathlib docs](https://docs.python.org/3/library/pathlib.html) · [Python for automation](../../Automation_Roadmap.md#02--python-for-automation) | every move is a `Path` operation |
| CLI flags, logging | [argparse](https://docs.python.org/3/library/argparse.html) · [logging HOWTO](https://docs.python.org/3/howto/logging.html) | safe flags + readable audit trail |
| Tests with `tmp_path` | [pytest docs](https://docs.pytest.org/en/stable/) · [Reliability module](../../Automation_Roadmap.md#08--reliability-testing--secrets) | file moves must be tested without touching real folders |

---

## 1. Problem

Every week the Downloads folder collects PDFs, images, installers, zips, and
"photo (copy).JPG". Sorting it by hand takes 10 minutes and one mistake can
overwrite a file.

**Goal:** one command that previews the moves, one flag that performs them
with a manifest, and one flag that undoes everything.

## 2. Inputs and outputs

| | |
|---|---|
| **Input** | a folder (`--source`) with files at its top level; hidden files and subfolders are skipped |
| **Output** | files moved into `<dest>/<Category>/` + `manifest.json` recording every `src → dst` |
| **Categories** | Images, Documents, Spreadsheets, Archives, Audio, Video, Code, Installers, Other |
| **Dependencies** | none beyond the Python standard library; pytest only for the tests |

## 3. A → Z roadmap

### Phase 1 — Preview (default)
`plan_moves(source, dest)` returns the list of moves without touching the disk.
Collision handling: `photo.jpg`, `photo (1).jpg`, … so nothing is overwritten.

### Phase 2 — Apply
`python organize.py --source <folder> --apply` moves files and writes
`manifest.json` with timestamps. Logs one line per move.

### Phase 3 — Undo
`python organize.py --undo --manifest <path>/manifest.json` moves every file
back in reverse order; missing files are skipped with a warning.

### Phase 4 — Tests
`tests/test_organize.py`: classification, hidden files skipped, dry-run does not
touch disk, apply + undo restores the original folder, collisions get suffixes,
second run is a no-op (idempotent), undo tolerates a missing file.

### Phase 5 — Schedule it (optional)
Run it daily with Task Scheduler / cron (roadmap module 07) with `--apply`.

**Run:**
```bash
python organize.py --demo                         # self-contained demo in a temp folder
python organize.py --source ~/Downloads           # dry-run preview
python organize.py --source ~/Downloads --apply   # move files + write manifest
python organize.py --undo --manifest ~/Downloads/organized/manifest.json
python -m pytest -q                               # 7 tests
```

## 4. Quality bar

| Check | Expected |
|---|---|
| Safe default | no move without `--apply` |
| Undo | `--undo` restores every file to its original path |
| Collisions | never overwrite; numeric suffix used |
| Hidden files | untouched (`.hidden` stays in source) |
| Idempotent | running again after `--apply` plans 0 moves |
| Logs | timestamped line per move |

## 5. What the sample run produced

`python organize.py --demo` moved 8 files (`.hidden` skipped):

```text
== DRY RUN ==
  archive.zip          -> Archives/
  budget.xlsx          -> Spreadsheets/
  mystery.xyz          -> Other/
  notes.txt            -> Documents/
  photo (copy).JPG     -> Images/
  photo.JPG            -> Images/
  report.pdf           -> Documents/
  song.mp3             -> Audio/

== APPLY ==
files left in source: ['.hidden']
organized tree: ['Archives/archive.zip', 'Audio/song.mp3', 'Documents/notes.txt',
  'Documents/report.pdf', 'Images/photo (copy).JPG', 'Images/photo.JPG',
  'Other/mystery.xyz', 'Spreadsheets/budget.xlsx', 'manifest.json']

== UNDO ==
restored 8 file(s); files in source: ['.hidden', 'archive.zip', 'budget.xlsx',
  'mystery.xyz', 'notes.txt', 'photo (copy).JPG', 'photo.JPG', 'report.pdf', 'song.mp3']

== IDEMPOTENCY ==
second plan after undo: 8 move(s) (expected 8)
```

`python -m pytest -q` → **7 passed**.

## 6. Deliverables

- [ ] `organize.py` with `--source`, `--dest`, `--apply`, `--manifest`, `--undo`, `--demo`
- [ ] `tests/test_organize.py` passing
- [ ] a README line with the dry-run → apply → undo sequence you ran
- [ ] bonus: schedule it and attach the log of one scheduled run

## 7. Common mistakes

1. Moving files by default (no dry-run) and discovering the mistake after.
2. `shutil.move` into an existing filename → silent overwrite. Use `unique_destination`.
3. Filtering `item.is_file()` but forgetting hidden files.
4. Building undo without a manifest — once moved, you cannot reconstruct the source path reliably.
5. Sorting by full filename instead of extension (`.tar.gz`, uppercase `.JPG`).
