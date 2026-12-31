# 🧭 Automation Roadmap

**Author:** Youssef Ibrahim Mohamed Soliman  
**GitHub:** https://github.com/Yosef-Ibrahim  
**Email:** youssefibrahimelisely@gmail.com  
**Phone:** 01119834356

> **📍 You are here:** Home → 🟧 Automation Track → Roadmap  
> **🔙 Before you:** [Automation Track overview](./README.md)  
> **▶️ Next step:** Module 01 in §1 below → [Projects](./projects/README.md) when a module tells you to build

> Twelve modules from "what should I automate?" to "it runs every day and I
> trust it". Time: ~8–10 weeks at 8–10 h/week, or ~16 weeks at 4–5 h/week.
> Python is the main tool; no-code tools (n8n, Power Automate, GitHub Actions)
> are taught where they are the right choice.

## 1. Recommended reading order

| Step | Module | Focus | Output you produce | Prerequisite | Time |
|---:|---|---|---|---|---|
| 01 | [Mindset & workflow](#01--mindset--the-automation-workflow) | trigger → action → verify → alert, ROI, when not to automate | one-page automation spec for a real task | none | 2 h |
| 02 | [Python for automation](#02--python-for-automation) | venv, pathlib, csv/json, argparse CLI, logging, functions | a CLI script skeleton you reuse | basic Python | 10 h |
| 03 | [Files & batch processing](#03--files--batch-processing) | walking folders, renaming, dedupe, zip, backup, bulk convert | file organizer (project 01) | 02 | 8 h |
| 04 | [Excel, CSV, PDF & email reports](#04--excel-csv-pdf--email-reports) | pandas/openpyxl reports, email with smtplib, attachments, dry-run | generated Excel report + email digest (projects 03, 04) | 02, 03 | 10 h |
| 05 | [Web scraping & REST APIs](#05--web-scraping--rest-apis) | requests, BeautifulSoup, pagination, rate limits, retries, API keys, JSON | price tracker (project 02) | 02 | 12 h |
| 06 | [Browser automation](#06--browser-automation) | Playwright: locators, waits, forms, downloads, sessions, headless | script that submits a local form and saves a screenshot | 02, 05 | 12 h |
| 07 | [Scheduling & workflow tools](#07--scheduling--workflow-tools) | cron / Task Scheduler, `schedule`, n8n, Power Automate, webhooks, idempotency | a scheduled job that runs daily | 03–05 | 10 h |
| 08 | [Reliability, testing & secrets](#08--reliability-testing--secrets) | retries, timeouts, logging, alerts, env-var secrets, pytest, manifest/undo | tests + log + alert for your scripts | 02 | 8 h |
| 09 | [Git, CI/CD & GitHub Actions](#09--git-cicd--github-actions) | branches, workflows, cron in Actions, secrets, artifacts, pre-commit | CI workflow running your tests on push and on schedule | 08 | 8 h |
| 10 | [Docker & deployment](#10--docker--deployment) | Dockerfile, compose, running scheduled jobs, monitoring | containerized script that runs anywhere | 09 | 8 h |
| 11 | [Low-code, RPA & integration patterns](#11--low-code-rpa--integration-patterns) | n8n / Make / Power Automate / RPA, when to pick each, approval flows | one no-code workflow that does a real task | 07 | 6 h |
| 12 | [Capstone & portfolio](#12--capstone--portfolio) | pick one real recurring task, measure hours saved, document | an automation with README, logs, tests, schedule, before/after time | 01–11 | ongoing |

**Project tie-in**

| Modules | Build |
|---|---|
| 02–03, 08 | [Project 01 — File Organizer CLI](./projects/01-file-organizer/) |
| 02, 05, 08 | [Project 02 — Price Tracker](./projects/02-price-tracker/) |
| 02, 04 | [Project 03 — Excel Report Generator](./projects/03-excel-report-generator/) |
| 04, 08 | [Project 04 — Email Digest Automation](./projects/04-email-digest-automation/) |
| 07, 09, 11 | [Project 05 — Scheduled Health Monitor](./projects/05-scheduled-health-monitor/) |

## 2. Two schedules

**Fast track (4 weeks, 20–25 h/week)** — for people who already write Python.

| Week | Modules | Deliverable |
|---:|---|---|
| 1 | 01, 02, 03, 08 | project 01 finished with tests and undo |
| 2 | 04, 05 | projects 03 and 02 finished |
| 3 | 06, 07, 09 | form automation + scheduled job in GitHub Actions |
| 4 | 10, 11, 12 | Dockerfile + n8n workflow + capstone |

**Standard track (10 weeks, 8–10 h/week)** — one or two modules per week, one
project every two weeks.

## 3. How to study each module

1. Read the **topics** list; mark the three items you cannot explain.
2. Study **one** resource for those items (not five).
3. Do the **practice** step on your own machine.
4. Ship the **output** artifact into your portfolio.
5. Add a 5-line README: what it does, how to run, what can go wrong.

---

## 01 — Mindset & the automation workflow

**Why:** Automation pays off only when the task is stable, repetitive, and
cheaper to automate than to keep doing by hand. Many "automation projects"
waste weeks on a task that changes every time.

**Topics**

- The loop: **trigger → gather → act → verify → log/alert**. Every automation is a variation of it.
- Task audit: list your recurring tasks, frequency, minutes each, error rate, how stable the steps are.
- ROI: build cost vs saved hours; break-even; maintenance cost.
- When **not** to automate: one-off tasks, tasks needing human judgement, unstable inputs, tasks that violate terms of service.
- Automation levels: manual-with-template → script → scheduled script → service/workflow tool → RPA (last resort).
- Failure modes by design: partial completion, duplicate runs, silent wrong data. Decide **before coding** what "success" means and how you will know it failed.

**Practice:** write an automation spec for one task you do weekly. Use this
template: goal, trigger, inputs, steps, output, definition of success, failure
alert, estimated minutes saved per week.

**Output:** `automation_spec.md` (one page).

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/3e/) — Al Sweigart | Free online book. The best first read for practical automation. Chapter 1–2 set the mindset. |
| 📄 | [Learning Resources — Automation §12](../Learning%20Resources/README.md) | The repo's verified index of every tool used in this track. |

**Checkpoint:** for your chosen task you can say in one sentence what triggers
it, what success looks like, and how you would notice a failure.

---

## 02 — Python for automation

**Why:** Automation scripts are short-lived only when written sloppily. The
features that separate a throwaway snippet from a reliable tool are few:
CLI arguments, logging, paths, error handling, and a virtual environment.

**Topics**

- Project setup: `python -m venv .venv`, `requirements.txt`, `src/` or single-file scripts with `if __name__ == "__main__":`.
- Paths: `pathlib.Path` (`/`, `glob`, `rglob`, `suffix`, `stem`, `exists`, `mkdir(parents=True, exist_ok=True)`), `os.environ` for config.
- Files: `open` with `encoding="utf-8"`, `csv.DictReader/DictWriter`, `json.load/dump`, `shutil` (copy, move, rmtree — carefully).
- CLI: `argparse` with subcommands/flags, `--dry-run` (default safe), exit codes.
- Functions and small modules: one function = one job (load, transform, save, notify); testable without side effects.
- Errors: `try/except` specific exceptions, raise with context, fail with non-zero exit code.
- Logging: `logging.basicConfig` with timestamps and levels; file + console; no `print` in real tools.
- Datetimes: `datetime`, `timedelta`, timezone basics (UTC storage, local display).
- if the task is installed via pip: console scripts / `python -m` entry point.

**Practice:** write a script with `argparse` that takes `--input`, `--output`,
and `--dry-run` flags, reads a CSV, logs counts, and exits non-zero if the
input is missing. You will extend this exact skeleton in projects 01–04.

**Output:** `template_cli.py` with args, logging, error handling.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [Automate the Boring Stuff — 3rd edition](https://automatetheboringstuff.com/3e/) | Chapters on Python basics, files, regex, CSV/JSON, Excel, email, web. Read alongside practice. |
| 📄 | [pathlib docs](https://docs.python.org/3/library/pathlib.html) | Reference for paths and globbing. |
| 📄 | [argparse docs](https://docs.python.org/3/library/argparse.html) | CLI flags and help text. |
| 📄 | [logging HOWTO](https://docs.python.org/3/howto/logging.html) | Levels, format, handlers. |
| 📄 | [csv docs](https://docs.python.org/3/library/csv.html) | Reading/writing CSV with proper quoting. |

**Checkpoint:** `python template_cli.py --help` prints useful help, and a
missing input prints a clear error and exits with code 1.

---

## 03 — Files & batch processing

**Why:** The most common "I waste an hour every week" task is files: downloads
folders, renamed exports, duplicate copies, zipped backups.

**Topics**

- Walking directories: `glob`, `rglob`, filtering hidden/system files, sorting deterministically.
- Classify files by extension/MIME/name pattern; choose destination folder; avoid overwriting (unique names with suffix or date).
- Dry-run vs apply; manifest JSON (what was moved where) so undo is possible.
- Rename pattern with regex/date; add prefix/suffix; normalise spaces and unicode.
- Duplicate detection: same name, same size+hash (`hashlib`).
- Archiving: `zipfile`/`shutil.make_archive`; dated backups; retention (delete older than N days — with care).
- Bulk convert (CSV → Parquet, images, PDFs) using small libraries; do not build a document-conversion framework.
- Watching folders: polling loop vs `watchdog` vs a scheduled job.

**Practice:** build the file organizer (project 01) and run it on a copy of
your real downloads folder, dry-run first.

**Output:** project 01 complete with tests.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [pathlib docs](https://docs.python.org/3/library/pathlib.html) | `glob`, `rglob`, `suffix`, `with_name`, `iterdir`. |
| 📄 | [Automate the Boring Stuff — 3rd edition](https://automatetheboringstuff.com/3e/) | The chapters on files, folder trees, and archives. |
| 📄 | [Project 01 — File Organizer](./projects/01-file-organizer/) | Runnable reference implementation. |

**Checkpoint:** the same folder organised twice produces zero duplicate moves.

---

## 04 — Excel, CSV, PDF & email reports

**Why:** Many recurring tasks end with "and send the report". Automating the
workbook and the email removes the most error-prone part: manual copying.

**Topics**

- Reading: `pandas.read_csv/read_excel` with dtype and date parsing; `sheet_name=None` for all sheets.
- Building Excel with `openpyxl`: multiple sheets, formulas (`=SUM(...)`, `=AVERAGEIFS(...)`), number formats, column widths, freeze panes, header styling, bar/line charts, conditional formatting.
- Template approach: open a pre-formatted workbook, fill cells, save under a dated name.
- PDF basics: generating a PDF report from a dataframe or HTML (library of choice), or filling a form; reading text from PDFs only when needed (text is not always extractable).
- Email with `smtplib` + `email.message.EmailMessage`: plain text, HTML body, attachments; SMTP host/port/TLS; app passwords.
- **Secrets:** SMTP host, port, user, password, recipients from environment variables or `.env`; never hard-coded.
- **Dry-run:** build and save the email as `.eml` instead of sending; open it in a mail client to verify.
- When to prefer a BI dashboard / Google Sheets / Power Automate instead of emailing Excel files.

**Practice:** projects 03 (Excel) and 04 (email digest), both runnable offline.

**Output:** `reports/monthly_report.xlsx` (project 03) and a dry-run `.eml` (project 04).

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [openpyxl docs](https://openpyxl.readthedocs.io/en/stable/) | Workbook, styles, charts, formulas. |
| 📄 | [email examples](https://docs.python.org/3/library/email.examples.html) | Official recipes for `EmailMessage`, attachments, HTML. |
| 📄 | [smtplib docs](https://docs.python.org/3/library/smtplib.html) | SMTP connection and TLS. |
| 📄 | [pandas I/O docs](https://pandas.pydata.org/docs/) | `read_csv`, `read_excel`, `to_excel`. |

**Checkpoint:** you can explain why a report generated from a template is
safer than hand-editing a workbook each month.

---

## 05 — Web scraping & REST APIs

**Why:** The data you need is often on a page or behind an API. Scraping is
allowed when it respects the site; an official API is always preferred.

**Topics**

- First question: **is there an API?** JSON API > HTML scraping > browser automation.
- HTTP essentials: GET/POST, headers, status codes, query params, JSON body, auth (API key header, bearer token), pagination (`page`, cursor), rate limits.
- `requests`: `Session`, `timeout=`, `headers={"User-Agent": ...}`, `raise_for_status()`, retries (`urllib3.Retry` / backoff), caching raw responses.
- HTML parsing with BeautifulSoup: `soup.select` / `find`, CSS selectors, text cleanup, handling missing elements, price/number parsing (`"1,299.00 EGP"` → float).
- Selector fragility: prefer stable attributes (`data-*`, ids) over long class chains; test parser on saved HTML fixtures, not live pages.
- Ethics & legality: `robots.txt`, terms of service, no login bypass, no personal data, polite delay between requests, identify your bot.
- Storing results: CSV/JSON history with a run timestamp, dedupe keys, "first seen" timestamps.
- Alerting: compare with previous snapshot, thresholds, notify (email/project 04, or workflow tool in module 07).
- When a site is JavaScript-only: check the network tab for an API first; if none, use module 06.

**Practice:** project 02 — parse a saved HTML fixture, then add an optional
live URL mode. Test at least four price formats.

**Output:** `tracker.py` + price history CSV + alert on drop.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [Requests docs](https://requests.readthedocs.io/en/latest/) | Sessions, params, headers, timeouts. |
| 📄 | [Beautiful Soup docs](https://beautiful-soup-4.readthedocs.io/en/latest/) | Parsers, search methods, CSS selectors. |
| 📄 | [Automate the Boring Stuff — 3rd edition](https://automatetheboringstuff.com/3e/) | The web-scraping chapters: requests, HTML parsing, browser automation intro. |
| 📄 | [Project 02 — Price Tracker](./projects/02-price-tracker/) | Runnable reference implementation with offline fixture. |

**Checkpoint:** your parser handles a missing price, a comma in the price, and
a currency symbol, and you can say which part of the page will break first.

---

## 06 — Browser automation

**Why:** Some sites only work through a real browser: login sessions,
JavaScript-rendered tables, multi-step forms, file uploads, downloads.
Playwright is the modern, reliable choice.

**Topics**

- Playwright setup: `pip install playwright`, `playwright install chromium`; headless vs headed for debugging.
- Locators: `get_by_role`, `get_by_label`, `get_by_text`, `get_by_placeholder` — accessible locators survive redesigns better than CSS paths.
- Auto-waiting: `expect(locator).to_be_visible()`, `wait_for_load_state`; never `sleep` as a default.
- Actions: `click`, `fill`, `select_option`, `check`, `press`, upload files (`set_input_files`), handle new tabs/dialogs.
- Reading data: `inner_text()`, `text_content()`, `get_attribute`, table rows; screenshots and PDFs for evidence.
- Sessions: `storage_state` (reuse login), environment variables for credentials; never commit login state.
- Downloads: `page.expect_download()`; saving to a dated folder.
- Trace/record: `playwright codegen` to discover locators; traces on failure.
- Verification: assert on the expected end state (URL, confirmation message, row count), not just "no error".

**Practice:** create a local HTML form (two fields + submit → JS shows a
confirmation). Write a Playwright script that fills it, submits, asserts the
confirmation text, and saves a screenshot. Then do the same against a practice
site (for example a public "automation practice" form) if you wish.

**Output:** `form_automation.py` with an assertion and a screenshot.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [Playwright for Python docs](https://playwright.dev/python/) | Installation, locators, assertions, downloads, auth state. |
| 📄 | [Automate the Boring Stuff — 3rd edition](https://automatetheboringstuff.com/3e/) | Browser automation chapter (Selenium-based) for concepts; use Playwright syntax from the docs above. |

> Not run in this repo: Playwright needs browser binaries (~100–300 MB) and is
> not installed by the repo. The code is a template; treat it as unverified
> until you run it on your machine.

**Checkpoint:** your script fails with a clear error if the confirmation text
never appears, instead of silently succeeding.

---

## 07 — Scheduling & workflow tools

**Why:** A script you run by hand is a convenience. A script that runs on
schedule is automation. Pick the simplest scheduler that fits where the code runs.

**Topics**

- OS schedulers: cron syntax (`* * * * *`), `crontab -e`, logs (`>> log 2>&1`), PATH and working-directory pitfalls; Windows Task Scheduler ("At startup", "Daily", "Run whether user is logged on or not", "Start in" folder).
- Python scheduler: `schedule` library for long-running processes; caveats (process must stay alive; no catch-up after downtime).
- Workflow tools: **n8n** (self-hostable, visual nodes, cron trigger, HTTP, IF, Code node), Make/Zapier (hosted), **Power Automate** (Microsoft ecosystem: scheduled cloud flow, approvals, Excel/SharePoint/Outlook connectors, desktop flows = RPA).
- Webhooks and triggers: inbound HTTP trigger, event-driven vs time-driven; idempotency keys.
- Idempotency and state: "already sent today?", lock files, last-run timestamp, dedupe keys.
- Failure handling: retries with backoff, alert channel (email/Slack/Teams), dead-letter/report, heartbeat (what if the scheduler silently stops?).
- Secrets in workflow tools: credentials store / connections, not inline in nodes; environment variables in self-hosted n8n.
- Choosing: script + cron (full control), n8n (many integrations, low code, self-hosted), Power Automate (Microsoft 365 org), RPA (only when no API/UI data access exists).

**Practice:** schedule one of your scripts daily on your OS, then recreate the
basic flow in n8n or Power Automate, then put it in GitHub Actions (module 09).
Compare logs and failure handling.

**Output:** a scheduled job with a log file and one alert path.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [crontab.guru](https://crontab.guru/) | Interactive cron expression explainer. |
| 📄 | [schedule docs](https://schedule.readthedocs.io/en/stable/) | Python in-process scheduler. |
| 📄 | [n8n docs](https://docs.n8n.io/) · [n8n courses](https://docs.n8n.io/courses/) | Nodes, triggers, credentials, self-hosting. The courses include a Level 1 + Level 2 path. |
| 📄 | [Power Automate docs](https://learn.microsoft.com/en-us/power-automate/) | Scheduled cloud flows, connectors, desktop flows. |
| 📄 | [Project 05 — Scheduled Health Monitor](./projects/05-scheduled-health-monitor/) | Runnable monitor with GitHub Actions and n8n templates. |

**Checkpoint:** if your job fails at 3 a.m., you learn about it before the
person who depends on the output does.

---

## 08 — Reliability, testing & secrets

**Why:** Automation that fails silently is worse than no automation. This
module is what makes the difference between a demo and a tool.

**Topics**

- Timeouts and retries: always set `timeout=`, retry on transient errors (429/5xx/network) with exponential backoff; do not retry validation errors.
- Logging design: one line per unit of work with an ID; log start, counts, failures, and duration; log to file and rotate (`logging.handlers.RotatingFileHandler`).
- Exceptions: catch only what you can handle; let unexpected errors fail loudly (non-zero exit), with a message a human can act on.
- Dry-run, confirm, undo: safe defaults; manifest; never `rmtree` a folder from user input without checks.
- Secrets: environment variables, `.env` + `.gitignore` (`.env`, `.env.*`), example file `.env.example` with names only; never log secrets; rotate when leaked.
- Testing with `pytest`: pure functions are easy to test (parser, classifier, cleaner); `tmp_path` for file tests; fixtures; tests for edge cases (missing field, weird price, duplicate name) not just the happy path.
- Data contracts: validate inputs before acting (required columns, row count, non-negative values); reject bad rows to a `rejects`/quarantine output instead of crashing or corrupting.
- Monitoring: status report each run, run duration, last-success timestamp, alert threshold.

**Practice:** write pytest tests for projects 01 and 02; add a `--dry-run`
flag; add a corrupt-input test. Run the suite.

**Output:** green test suite + log file + a documented failure/alert path.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [pytest docs](https://docs.pytest.org/en/stable/) | `tmp_path`, fixtures, asserts, parametrize. |
| 📄 | [logging HOWTO](https://docs.python.org/3/howto/logging.html) | Formatters, handlers, log levels. |
| 📄 | [Requests docs — timeouts](https://requests.readthedocs.io/en/latest/user/quickstart/#timeouts) | Timeouts and error handling for HTTP automation. |

**Checkpoint:** you can break your script on purpose (bad file, missing field,
empty input) and it tells you exactly what went wrong without losing data.

---

## 09 — Git, CI/CD & GitHub Actions

**Why:** Running your script on your laptop is fragile. Running it in CI gives
you versioned code, automatic tests, a schedule, logs, and secret storage for free.

**Topics**

- Git essentials: `.gitignore` for artifacts, logs, `.env`, data; small commits; branches; pull requests.
- GitHub Actions basics: `on:` triggers (`push`, `pull_request`, `schedule`, `workflow_dispatch`), jobs, `runs-on`, `steps`, `uses`/`run`, `working-directory`.
- Cron in Actions: UTC only, minimum ~5-minute granularity, scheduled workflows can be delayed; `workflow_dispatch` for manual runs.
- Secrets & config: `${{ secrets.NAME }}` and `env:`; never echo secrets; `permissions:` least privilege.
- Caching & setup: `actions/setup-python`, `cache: 'pip'`, `pip install -r requirements.txt`.
- Artifacts and reporting: `actions/upload-artifact` for reports, screenshots, and logs; job summary; failing job notifications.
- Running tests in CI: `pytest` on push/PR; a workflow that fails blocks bad merges (check branch protection).
- Alternative CI for scheduled jobs: OS cron / Task Scheduler for local files; n8n / Power Automate when the task lives in cloud apps.
- Pre-commit / formatting: `ruff`/`black` as optional quality gates.

**Practice:** write a workflow that runs `pytest` on push and a scheduled
workflow that runs a script and uploads a report artifact. Dry-run it with
`workflow_dispatch`.

**Output:** working `.github/workflows/*.yml` (template in project 05).

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [GitHub Actions docs](https://docs.github.com/en/actions) | Concepts and reference. |
| 📄 | [Actions quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart) | First workflow from zero. |
| 🎬 | [Git and GitHub](https://www.youtube.com/watch?v=Q6G-J54vgKc) — بالعربي Big Data | Arabic pass over init, commits, branches, remotes, pull requests. |
| 📄 | [Project 05 — Scheduled Health Monitor](./projects/05-scheduled-health-monitor/scheduled-monitor.yml) | Workflow template for a scheduled job. |

**Checkpoint:** push a broken test on a branch and see CI fail; fix it and see it pass.

---

## 10 — Docker & deployment

**Why:** "It works on my machine" breaks scheduled automation. A container
pins the OS libraries, Python version, and dependencies so the job behaves the
same on a server, a VM, or CI.

**Topics**

- Dockerfile for a script: `FROM python:3.12-slim`, `WORKDIR`, `COPY requirements.txt`, `RUN pip install --no-cache-dir`, `COPY . .`, `CMD ["python", "src/main.py"]`.
- `.dockerignore` (`.venv`, `__pycache__`, data, `.env`, logs).
- Config in containers: environment variables, `docker run -e`, `--env-file`; mounting volumes for input/output files.
- Docker Compose for multi-service automations (job + database, or job + n8n).
- Running scheduled jobs in containers: host cron calling `docker run`, cron inside the container, or an orchestrator (Airflow in [data-engineering](../data-engineering/10-data-pipelines/Data_Pipelines.md)).
- Logs: stdout/stderr is the container log; don't hide them in files.
- Deployment targets: a small VM / VPS with cron, GitHub Actions runner, cloud scheduler (Cloud Run jobs, Azure Container Apps jobs). Keep secrets in the platform's secret store.
- Monitoring: health endpoints/output reports, exit codes, external uptime checks.

**Practice:** containerize project 02 or 04 (a script that does not need
interactive input), run it once with a mounted output folder, then schedule it
with host cron.

**Output:** `Dockerfile` + `docker compose run <service>` working, and a
short README with the deploy command.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🎬 | [Docker and Kubernetes](https://www.youtube.com/watch?v=PrusdhS2lmo) — بالعربي Big Data | Images, containers, compose. Do this before deploying. |
| 📄 | [Data Pipelines & Orchestration](../data-engineering/10-data-pipelines/Data_Pipelines.md) | Airflow concepts when cron is not enough. |

> Not run in this repo: Docker may not be installed on the reader's machine.
> The Dockerfile is a template; build and run it locally before relying on it.

**Checkpoint:** a teammate with only Docker can run your script on their
machine with one documented command.

---

## 11 — Low-code, RPA & integration patterns

**Why:** Many business automations live in Microsoft 365 or SaaS apps where
code is the wrong tool. Knowing when to reach for Power Automate, n8n, or RPA
is a senior skill.

**Topics**

- Tool map: n8n / Make / Zapier (SaaS integrations), Power Automate (Microsoft 365: Outlook, Excel, SharePoint, Teams, approvals), UiPath / Power Automate Desktop (RPA: clicks a desktop UI).
- n8n core nodes: Schedule/Webhook trigger, HTTP Request, IF/Switch, Set, Code, Merge, error workflow; credentials; retries; self-hosting with Docker.
- Power Automate core: trigger (scheduled / "when a new email arrives" / "when a file is created"), actions (Get rows from Excel, Send email, Post Teams message, Approval), expressions, environment variables, run history.
- Approvals and human-in-the-loop: send → wait for approval → continue; timeouts.
- Integration patterns: polling vs webhook; queue/retry; mapping tables; avoiding loops that email everyone twice; handling duplicate triggers.
- RPA: when there is no API, when records must be entered in a desktop app; fragile UI, security concerns, always a last resort and needs a documented runbook.
- Choosing matrix: developer skill, hosting, cost per run, data sensitivity, integrations needed.
- Cost and governance: connector licences, sharing, ownership, audit logs.

**Practice:** recreate one of your scripts as a no-code workflow: e.g. a
scheduled n8n workflow that fetches a URL, IF the status is not 200, posts a
message; or a Power Automate flow that runs daily, reads a file, and sends a
Teams summary.

**Output:** exported `n8n_workflow.json` (or a Power Automate flow with a
screenshot of the run history) + README explaining why this tool was chosen.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [n8n docs](https://docs.n8n.io/) · [n8n courses](https://docs.n8n.io/courses/) | Nodes, triggers, credentials, error handling. |
| 📄 | [Power Automate docs](https://learn.microsoft.com/en-us/power-automate/) | Cloud flows, connectors, approvals, desktop flows. |
| 📄 | [Project 05 — Scheduled Health Monitor](./projects/05-scheduled-health-monitor/n8n_workflow.json) | Ready-to-import n8n workflow template. |

**Checkpoint:** you can justify why one task should be a Python script with
cron and another is better as a Power Automate flow.

---

## 12 — Capstone & portfolio

**Why:** The portfolio is not ten tutorials. It is one or two automations that
a real person (or you) uses, with evidence that it saves time and does not fail
quietly.

**Topics**

- Pick a real recurring task you actually do: weekly report, inbox triage, download-and-rename, backup, monitor, data sync. Do not invent a fake task.
- Measure before/after: minutes per run before, runtime after, how many runs per week, estimated hours saved per month, error rate.
- Package: README with problem → what it does → diagram/flow → how to run → schedule → failure handling → what I would improve.
- Demo: a short GIF/recording of a dry-run or a screenshot of a successful scheduled run + logs; for no-code, the run history.
- Test and harden: edge cases, empty input, bad network, secrets out of code, a `--dry-run`.
- Show the limits: what it does not automate, what still needs a human, what breaks if the target site changes.
- Publish honestly: no exaggerated claims; numbers measured.

**Practice:** complete one capstone using a template from projects 01–05 as a
starting point. Write a 10-line README and record the time saved over two
weeks.

**Output:** a capstone repo + one-paragraph post: the task, the loop diagram,
the measured saving, the lesson.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [REVIEW.md](../REVIEW.md) · [SUBMISSION_TEMPLATE.md](../SUBMISSION_TEMPLATE.md) | The repo's grading rubric and submission layout. |
| 📄 | [Project 01](./projects/01-file-organizer/) – [Project 05](./projects/05-scheduled-health-monitor/) | Reference implementations you can extend. |

**Checkpoint:** you can hand your capstone to a non-technical colleague and
they can run it from the README.

---

## 4. Choosing the right tool — quick reference

| Need | Use |
|---|---|
| Local files, rename/organize/convert | Python script + Task Scheduler / cron |
| Recurring report from CSV/Excel | Python + pandas/openpyxl, scheduled; email dry-run first |
| Data behind a public site | Official API → requests + BeautifulSoup (respect `robots.txt`) |
| Site that needs login or JS rendering | Playwright against your own account, or ask for an API |
| Many SaaS integrations, low code, self-hosted | n8n |
| Microsoft 365 org (Outlook, Excel, Teams, approvals) | Power Automate |
| Code + tests + schedule + logs with zero server | GitHub Actions |
| Repeatable job on any server | Docker + scheduler |
| Desktop app with no API | RPA (last resort) |

## 5. Practice links (verified)

| Type | Resource | Use |
|---|---|---|
| 📄 | [Automate the Boring Stuff (3rd ed.)](https://automatetheboringstuff.com/3e/) | Free book: Python basics → files → Excel → email → web → GUI. |
| 📄 | [Python `pathlib`](https://docs.python.org/3/library/pathlib.html) · [`argparse`](https://docs.python.org/3/library/argparse.html) · [`logging` HOWTO](https://docs.python.org/3/howto/logging.html) | Core stdlib for every script in this track. |
| 📄 | [Requests](https://requests.readthedocs.io/en/latest/) · [Beautiful Soup](https://beautiful-soup-4.readthedocs.io/en/latest/) | HTTP and HTML parsing. |
| 📄 | [Playwright for Python](https://playwright.dev/python/) | Browser automation. |
| 📄 | [openpyxl](https://openpyxl.readthedocs.io/en/stable/) · [email examples](https://docs.python.org/3/library/email.examples.html) · [smtplib](https://docs.python.org/3/library/smtplib.html) | Excel reports and email. |
| 📄 | [schedule](https://schedule.readthedocs.io/en/stable/) · [crontab.guru](https://crontab.guru/) | In-process and OS scheduling. |
| 📄 | [n8n docs](https://docs.n8n.io/) · [Power Automate docs](https://learn.microsoft.com/en-us/power-automate/) | Low-code workflow tools. |
| 📄 | [GitHub Actions docs](https://docs.github.com/en/actions) · [quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart) | CI and scheduled workflows. |
| 📄 | [pytest docs](https://docs.pytest.org/en/stable/) | Tests for parsers, cleaners, file logic. |

## 📬 Contributing

Have a correction, a workflow template, or a task worth automating? Contact:

- **Youssef Ibrahim Mohamed Soliman**
- 📱 01119834356
- 📧 youssefibrahimelisely@gmail.com
- 💻 https://github.com/Yosef-Ibrahim
