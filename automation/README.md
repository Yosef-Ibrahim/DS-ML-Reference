# 🟧 Automation Track — Complete Roadmap & Projects

**Author:** Youssef Ibrahim Mohamed Soliman  
**GitHub:** https://github.com/Yosef-Ibrahim  
**Email:** youssefibrahimelisely@gmail.com  
**Phone:** 01119834356

> **📍 You are here:** Home → 🟧 Automation Track  
> **🔙 Before you:** none — start here. Basic Python helps; module 02 reviews what you need.  
> **▶️ Next step:** [Automation Roadmap](./Automation_Roadmap.md) → then [Projects](./projects/README.md)

> Automation is the discipline of making a computer do a recurring task
> correctly, on time, without you watching. This track starts from Python
> scripting, then adds web scraping, browser automation, scheduling, no-code
> workflow tools (n8n / Power Automate), GitHub Actions, logging, testing,
> and Docker — ending in five complete projects.

## 1. What you will be able to do

By the end of the track:

- Turn a manual recurring task into a script with a CLI, dry-run mode, and logs.
- Pull data from files, Excel, web pages, REST APIs, and browser-only sites.
- Schedule work reliably: cron / Task Scheduler, `schedule`, n8n, Power Automate, GitHub Actions.
- Handle failure like a professional: retries, timeouts, alerts, secrets in env vars, idempotency, undo.
- Choose correctly between code, no-code workflow tools, and RPA.
- Ship an automation that a teammate can run and trust.

## 2. Who this track is for

- Anyone who does the same copy/paste/rename/download/update task more than
  once a week.
- Data analysts and data engineers who want their reports to run themselves.
- Python learners who know the basics and want real, useful programs.
- Ops/support people moving toward scripting and IT automation.

Requirements: basic Python (variables, loops, functions) helps but module 02
reviews the exact features automation needs. No prior ops or networking
knowledge is assumed.

## 3. The roadmap in one picture

```text
01 Automation mindset (trigger → action → verify → alert; when NOT to automate)
        │
02 Python for automation (files, pathlib, csv/json, argparse, logging, venv)
        │
03 Files & batch jobs ──────────────► 08 Reliability (errors, retries, logs, tests, undo)
        │                                       │
04 Excel / CSV / PDF / email reports            │
        │                                       │
05 Web scraping & REST APIs                     │
        │                                       │
06 Browser automation (Playwright)              │
        │                                       │
07 Scheduling & workflow tools (cron, n8n, Power Automate)
        │                                       │
09 Git, CI/CD & GitHub Actions ────► 10 Docker & deployment
        │
11 Low-code / RPA choices & integration patterns
        │
12 Capstone & portfolio (one real task, measured hours saved)
```

Full module detail, links and checkpoints:
**[`Automation_Roadmap.md`](./Automation_Roadmap.md)**.

## 4. Projects

Five complete, runnable projects. Every one includes a CLI, offline sample
data or fixture, logs, and tests where meaningful.

| # | Project | What it automates | New skill |
|---|---|---|---|
| 01 | [File Organizer CLI](./projects/01-file-organizer/) | sorts a messy download folder by type with dry-run, manifest, and undo | pathlib, shutil, argparse, logging, pytest |
| 02 | [Price Tracker](./projects/02-price-tracker/) | parses a product page, records price history, alerts on drops | requests + BeautifulSoup, CSV history, parser tests |
| 03 | [Excel Report Generator](./projects/03-excel-report-generator/) | turns raw CSVs into a formatted Excel workbook with formulas and a chart | pandas + openpyxl, templates, repeatable reports |
| 04 | [Email Digest Automation](./projects/04-email-digest-automation/) | builds an HTML KPI digest and sends it by SMTP (dry-run writes `.eml`) | email/HTML, env-var secrets, safe sending |
| 05 | [Scheduled Health Monitor](./projects/05-scheduled-health-monitor/) | checks URLs on a schedule, writes a report, fails loudly | GitHub Actions cron, n8n workflow, alerting |

## 5. Folder layout

```text
automation/
├── README.md                    # this file
├── Automation_Roadmap.md        # 12 modules, links, checkpoints, schedule
└── projects/
    ├── README.md
    ├── 01-file-organizer/
    │   ├── README.md
    │   ├── organize.py
    │   └── tests/test_organize.py
    ├── 02-price-tracker/
    │   ├── README.md
    │   ├── tracker.py
    │   ├── fixtures/product.html
    │   └── tests/test_tracker.py
    ├── 03-excel-report-generator/
    │   ├── README.md
    │   ├── build_report.py
    │   ├── requirements.txt
    │   └── data/                  # seeded sample CSVs
    ├── 04-email-digest-automation/
    │   ├── README.md
    │   ├── send_digest.py
    │   └── data/
    └── 05-scheduled-health-monitor/
        ├── README.md
        ├── monitor.py
        ├── targets.json
        ├── scheduled-monitor.yml  # GitHub Actions workflow template
        └── n8n_workflow.json      # n8n workflow template
```

## 6. Safety rules for every automation

1. **Dry-run first.** No script moves, deletes, or sends anything without an explicit `--apply` / `--send` flag.
2. **Secrets stay out of code.** API keys, SMTP passwords, and tokens come from environment variables and are never committed.
3. **Log everything.** One line per action, with timestamps, to stdout or a log file.
4. **Make it idempotent.** Running it twice must not duplicate work (dedupe by key, check before write).
5. **Leave a trail.** A manifest, report, or backup so a mistake can be undone or explained.
6. **Respect limits.** `robots.txt`, rate limits, and terms of service for any site you scrape; use an official API when one exists.

## 7. Related

- [Learning Resources — §12 Automation](../Learning%20Resources/README.md) — verified docs and courses for every module.
- [Data Analysis track](../data-analysis/) — the analysis that automation should run on a schedule.
- [Data Engineering track](../data-engineering/) — pipelines, orchestration and Airflow for larger systems.
- [Docker & deployment notes](../Learning%20Resources/README.md) — §9 and §10 of the resource index.
- [REVIEW.md](../REVIEW.md) · [SUBMISSION_TEMPLATE.md](../SUBMISSION_TEMPLATE.md) — how submitted work is graded.
