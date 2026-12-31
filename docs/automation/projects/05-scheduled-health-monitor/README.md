# 05 — Scheduled Health Monitor

> **📍 You are here:** Home → 🟧 Automation → Projects → 05 — Scheduled Health Monitor  
> **🔙 Before you:** [04 — Email Digest Automation](../04-email-digest-automation/README.md) → [Projects index](../README.md)  
> **▶️ Next step:** back to [Projects index](../README.md) → [Projects Curriculum](../../../projects/CURRICULUM.md) for cross-track projects


| | |
|---|---|
| **Track** | 🟧 Automation |
| **Automates** | checking a list of URLs on a schedule → latency/status report → alert + non-zero exit on failure |
| **Skills** | JSON config, HTTP health checks, GitHub Actions cron, n8n workflow template, failure alerting |
| **Difficulty** | ⭐⭐ |
| **Time** | 1–2 days |
| **Roadmap modules** | [07](../../Automation_Roadmap.md#07--scheduling--workflow-tools) · [09](../../Automation_Roadmap.md#09--git-cicd--github-actions) · [11](../../Automation_Roadmap.md#11--low-code-rpa--integration-patterns) |

---

## 0. Tracks, roles & prerequisites

**Role:** 🟧 automation engineer

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| JSON config, `urllib`, exit codes | [Python for automation](../../Automation_Roadmap.md#02--python-for-automation) · [urllib.request](https://docs.python.org/3/library/urllib.request.html) | the monitor is one config-driven script |
| Scheduling concepts | [Scheduling & workflow tools](../../Automation_Roadmap.md#07--scheduling--workflow-tools) · [crontab.guru](https://crontab.guru/) | when and how often it runs |
| GitHub Actions workflow, cron, artifacts | [Actions docs](https://docs.github.com/en/actions) · [quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart) | the serverless scheduler used here |
| n8n nodes, triggers, IF | [n8n courses](https://docs.n8n.io/courses/) | the no-code alternative |

---

## 1. Problem

Your docs site, or a client's API, should be up. You find out from a user
message. You want a check that runs every 6 hours, records status and latency,
and tells you loudly (a failed run, an issue, a notification) when something
is down.

**Goal:** one small monitor with **two schedulers shown side by side**:
GitHub Actions (code + tests + logs + issues) and n8n (visual workflow, same
loop), plus the Power Automate equivalent described in the roadmap.

## 2. Inputs and outputs

| | |
|---|---|
| **Input** | `targets.json` — list of `{name, url, expect_status, max_latency_ms}` (3 targets: example.com, python.org, the docs site) |
| **Output** | `reports/latest.md` — timestamped Markdown table (status, latency, OK/FAIL, detail); console table |
| **Exit code** | `0` all healthy · `1` at least one failure · `2` config missing/invalid |
| **Dependencies** | standard library only (`urllib`, `json`, `argparse`) |

## 3. A → Z roadmap

### Phase 1 — Config
`targets.json` holds names, URLs, expected status, latency budget. Adding a
target must not require code changes.

### Phase 2 — Check
For each target: request with User-Agent and timeout, catch `HTTPError`
(status recorded), catch other exceptions as `ERR`, measure latency with
`perf_counter`. `ok = status == expect and latency <= max_latency`.

### Phase 3 — Report + exit code
Write `reports/latest.md` with timestamp, counts, and one row per target. Print
one line per target and a final alert line to stderr when anything failed.
Exit 1 → a scheduler sees a failed job.

### Phase 4 — Test failures on purpose
Point one target at a bad URL or an unreachable host and confirm exit code 1
and the `❌ FAIL` row. Try an invalid JSON config → exit 2.

### Phase 5 — Schedule (GitHub Actions)
Copy `scheduled-monitor.yml` to `.github/workflows/` in your repo. It runs on
`cron: "0 */6 * * *"`, on manual dispatch, uploads `reports/latest.md` as an
artifact, and on failure opens an issue labeled `automation-alert` using
`GITHUB_TOKEN`. Needs `permissions: issues: write`.

### Phase 6 — Alternative: n8n
Import `n8n_workflow.json` into n8n: Schedule Trigger (every 6 hours) →
HTTP Request (full response, never error) → Code (build status summary) → IF
(ok = false) → healthy branch / alert placeholder. Connect an Email, Slack,
or Teams node to the alert branch.

### Phase 7 — Power Automate (equivalent)
Scheduled cloud flow (every 6 hours) → "Send an HTTP request" / HTTP action →
Condition on status code → if not 200: post Teams message + create Planner
task. Same loop, different runner.

**Run:**
```bash
python monitor.py --config targets.json
```

## 4. Quality bar

| Check | Expected |
|---|---|
| Config-driven | new target = JSON edit only |
| Latency budget | slow target fails even when status is 200 |
| Failure is loud | exit code 1 + stderr alert + report row |
| Bad config | exit code 2 with a clear message |
| Schedule | workflow uses UTC cron, manual dispatch enabled, least-privilege permissions |
| No secrets | workflow does not echo tokens; monitor itself needs none |

## 5. What the sample run produced

`python monitor.py --config targets.json` (live run; latencies vary per run):

```text
[OK  ] Example        status=200  latency=  665.1 ms  ok
[OK  ] Python.org     status=200  latency=  302.2 ms  ok
[OK  ] Docs site      status=200  latency=  596.7 ms  ok
wrote reports/latest.md
all targets healthy
```

`reports/latest.md` starts with `3/3 targets healthy`. The n8n template loads
with 6 nodes: Every 6 hours, Check URL, Build summary, Failed?, Healthy,
Alert placeholder (JSON validated).

> The GitHub Actions workflow is a **template** stored inside this project; it
> has not been copied to `.github/workflows/` and was not executed in CI here.
> Copy it to your repo and run it once with `workflow_dispatch` before relying
> on it. The n8n JSON was validated as JSON and imported structure only; it was
> not executed in an n8n instance.

## 6. Deliverables

- [ ] `monitor.py`, `targets.json` with at least 3 targets
- [ ] `reports/latest.md` from a real run, plus one real failure run (exit 1)
- [ ] `scheduled-monitor.yml` + a screenshot of one successful Actions run
- [ ] `n8n_workflow.json` imported and run once (run history screenshot)
- [ ] a 3-line explanation of why you would choose Actions vs n8n vs Power Automate for this task

## 7. Common mistakes

1. `urlopen` without `timeout` → the job hangs until the runner kills it.
2. Treating any exception as "down" without recording the HTTP status code.
3. Alerting on every run (noise) or never (silent failure) — alert on state
   changes or failures, with the timeout and threshold written down.
4. Cron in Actions using local time or running every minute (UTC only; GitHub
   may delay scheduled runs; minimum interval ~5 minutes).
5. Committing a token into the workflow YAML instead of `${{ secrets.* }}`.
6. Checking only HTTP 200 for a page whose content requires a login (a login
   page returns 200 too).
