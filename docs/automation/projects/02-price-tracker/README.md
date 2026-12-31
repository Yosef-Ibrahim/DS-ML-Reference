# 02 — Price Tracker

> **📍 You are here:** Home → 🟧 Automation → Projects → 02 — Price Tracker  
> **🔙 Before you:** [01 — File Organizer CLI](../01-file-organizer/README.md) → [Projects index](../README.md)  
> **▶️ Next step:** [03 — Excel Report Generator](../03-excel-report-generator/README.md)


| | |
|---|---|
| **Track** | 🟧 Automation |
| **Automates** | reading a product page → appending to price history CSV → alerting on a price drop |
| **Skills** | requests + BeautifulSoup, HTML fixtures, parsing, CSV history, alert thresholds, tests |
| **Difficulty** | ⭐⭐ |
| **Time** | 1–2 days |
| **Roadmap modules** | [02](../../Automation_Roadmap.md#02--python-for-automation) · [05](../../Automation_Roadmap.md#05--web-scraping--rest-apis) · [08](../../Automation_Roadmap.md#08--reliability-testing--secrets) |

---

## 0. Tracks, roles & prerequisites

**Role:** 🟧 automation engineer

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| HTTP basics, status codes, headers | [Web scraping & REST APIs](../../Automation_Roadmap.md#05--web-scraping--rest-apis) · [Requests docs](https://requests.readthedocs.io/en/latest/) | fetching a page safely with a timeout and User-Agent |
| HTML parsing / CSS selectors | [Beautiful Soup docs](https://beautiful-soup-4.readthedocs.io/en/latest/) | extracting title, price, stock |
| CSV + logging | [Python for automation](../../Automation_Roadmap.md#02--python-for-automation) | history file and run log |
| Parser tests | [pytest](https://docs.pytest.org/en/stable/) · [Reliability](../../Automation_Roadmap.md#08--reliability-testing--secrets) | parsers break silently; tests catch it |

---

## 1. Problem

You watch a product price. Checking the page every day by hand is wasted time
and easy to forget. You want: one run per day → one row appended to a history
file → a clear alert only when the price falls meaningfully (or hits a target).

**Safety rule:** default mode is **offline** against a saved HTML fixture. The
`--url` mode fetches a live page with `requests`; it needs network and is not
part of the test suite. Respect `robots.txt` and the site's terms.

## 2. Inputs and outputs

| | |
|---|---|
| **Input** | `--html fixtures/product.html` (offline) or `--url <product page>` (live) |
| **Output** | one row appended to `data/price_history.csv` (run_date, product_id, title, price, currency, in_stock, source) and a JSON summary with the alert decision |
| **Alert rule** | alert when price drops ≥ `--threshold-pct` vs the previous snapshot, or price ≤ `--target` |
| **Dependencies** | `beautifulsoup4`, `requests`; `pytest` for tests |

## 3. A → Z roadmap

### Phase 1 — Save a fixture
Save a product page's HTML to `fixtures/product.html`. The parser is built and
tested against the fixture, not the live site.

### Phase 2 — Parser
`parse_price("EGP 1,299.00") → 1299.0`; supports comma thousands and dot
decimals, rejects empty/zero/negative/free. `parse_product(html)` returns
product_id, title, price, currency, in_stock. Missing price element raises a
clear `ValueError` (caught in `main` → exit 1).

### Phase 3 — History
`load_history` / `append_history` write CSV with a header only on first write.
Each run carries a `--run-date` option for reproducible demos.

### Phase 4 — Alert logic
`check_alert(history, new_price, threshold_pct, target)`: no baseline on first
observation (never alerts), drop % versus last observed price, target check,
reason string.

### Phase 5 — Live mode (optional)
`python tracker.py --url <page> ...` via `requests.get(timeout=15, headers=...)`.
Add polite delay if you loop over many pages; an official API is always better.

### Phase 6 — Schedule
Run daily with cron / Task Scheduler / GitHub Actions (roadmap module 07/09);
pipe output to a log; route alerts to email (project 04) or n8n.

**Run:**
```bash
python tracker.py --html fixtures/product.html --history data/price_history.csv --run-date 2026-12-01
python tracker.py --html fixtures/product.html --history data/price_history.csv --threshold-pct 10 --target 1200
python -m pytest -q     # 19 tests
```

## 4. Quality bar

| Check | Expected |
|---|---|
| Offline tests | parser, price formats, stock, alert logic covered without network |
| Bad input | empty/missing price fails with a clear message and exit code 1 |
| History | one row per run, header written once, no duplicate header |
| Alert | first run never alerts; no alert on small drops; target overrides threshold |
| Limits | selector fragility documented next to the parser |

## 5. What the sample run produced

`python tracker.py --html fixtures/product.html --history data/price_history.csv --run-date 2026-12-01`:

```json
{
  "product_id": "SKU-4821",
  "title": "Wireless Noise-Cancelling Headphones",
  "price": 1299.0,
  "currency": "EGP",
  "in_stock": true,
  "source": "fixtures\\product.html",
  "run_date": "2026-12-01",
  "alert": { "alert": false, "reason": "price unchanged or higher", "drop_pct": 0.0 },
  "history_rows": 1
}
```

`data/price_history.csv` after the run:

```csv
run_date,product_id,title,price,currency,in_stock,source
2026-12-01,SKU-4821,Wireless Noise-Cancelling Headphones,1299.00,EGP,true,fixtures\product.html
```

`python -m pytest -q` → **19 passed** (price formats, bad values, fixture
parsing, missing price, out-of-stock, history append/reload, four alert cases).

## 6. Deliverables

- [ ] `tracker.py` with `--html` / `--url`, `--history`, `--threshold-pct`, `--target`
- [ ] `fixtures/product.html`
- [ ] `tests/test_tracker.py` passing
- [ ] a short note on what on the page would break your parser first
- [ ] optional: a scheduled run + log showing one real alert

## 7. Common mistakes

1. Hard-coding a long CSS path (`div > div:nth-child(3) > span`) — one redesign breaks it.
2. Scraping without `timeout=` or a User-Agent; a hanging request blocks the schedule.
3. Not saving the raw HTML → impossible to debug a parser failure later.
4. Alerting on the first observation ("price dropped 0%").
5. Using `sleep()` in a loop without rate limits; hammering the site.
6. Ignoring `robots.txt` / terms and scraping a site that offers an API.
