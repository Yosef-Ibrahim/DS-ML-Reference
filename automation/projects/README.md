# Automation Projects

**Author:** Youssef Ibrahim Mohamed Soliman  
**GitHub:** https://github.com/Yosef-Ibrahim  
**Email:** youssefibrahimelisely@gmail.com  
**Phone:** 01119834356

> **📍 You are here:** Home → 🟧 Automation Track → Projects  
> **🔙 Before you:** [Automation Roadmap](../Automation_Roadmap.md)  
> **▶️ Next step:** [Project 01 — File Organizer CLI](./01-file-organizer/README.md)

Five automation projects that actually run. Each has a CLI, a safe default
(dry-run), a log, and where it matters, tests. None needs a paid service, a
cloud account, or committed secrets.

## Projects

| # | Project | Automates | Runs offline? | Key files |
|---|---|---|---|---|
| 01 | [File Organizer](./01-file-organizer/) | sorting a messy folder into type subfolders, with undo | ✅ | `organize.py`, `tests/` |
| 02 | [Price Tracker](./02-price-tracker/) | product page → price history CSV → drop alert | ✅ (HTML fixture; `--url` optional) | `tracker.py`, `fixtures/`, `tests/` |
| 03 | [Excel Report Generator](./03-excel-report-generator/) | raw CSVs → formatted Excel workbook with formulas and chart | ✅ | `build_report.py`, `data/` |
| 04 | [Email Digest Automation](./04-email-digest-automation/) | HTML KPI digest + SMTP send (`--send`), dry-run to `.eml` | ✅ (dry-run) | `send_digest.py`, `data/` |
| 05 | [Scheduled Health Monitor](./05-scheduled-health-monitor/) | URL checks → report → fail loudly, on a schedule | ✅ (needs network for live URLs) | `monitor.py`, `targets.json`, YAML + n8n JSON |

## Suggested order

1. **01 File Organizer** — pure Python stdlib: paths, CLI, logging, dry-run, manifest, undo, tests.
2. **02 Price Tracker** — HTTP + HTML parsing + history + alert, with offline fixture tests.
3. **03 Excel Report Generator** — pandas + openpyxl report automation.
4. **04 Email Digest** — composing and "sending" email safely with env-var secrets.
5. **05 Scheduled Health Monitor** — GitHub Actions cron + n8n workflow template + failure alerting.

## Run commands

```bash
cd automation/projects/<project>
# project 01
python organize.py --demo --apply
pytest -q
# project 02
python tracker.py --html fixtures/product.html --history data/price_history.csv --threshold 1200
pytest -q
# project 03
pip install -r requirements.txt
python build_report.py
# project 04
python send_digest.py --dry-run
# project 05
python monitor.py --config targets.json
```

Every project states what the sample run printed in its README. Re-run it to
confirm the same output.

## Safety rules (apply to your own automation too)

- Dry-run by default; `--apply` / `--send` is explicit.
- Logs include timestamps and counts.
- Secrets from environment variables only; `.env` is gitignored.
- Idempotent: run twice → no duplicates.
- Manifest/report left behind for undo or audit.

## 📬 Contributing

Have a cleaner implementation, a new test case, or an automation idea? Contact:

- **Youssef Ibrahim Mohamed Soliman**
- 📱 01119834356
- 📧 youssefibrahimelisely@gmail.com
- 💻 https://github.com/Yosef-Ibrahim
