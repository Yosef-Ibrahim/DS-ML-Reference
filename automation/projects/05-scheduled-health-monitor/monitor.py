"""Scheduled health monitor: check URLs, write a Markdown report, fail loudly.

Reads targets from a JSON config:
  [{"name": "Example", "url": "https://example.com", "expect_status": 200, "max_latency_ms": 5000}]

Each run:
  * checks every target (status code + latency, with timeout)
  * writes a Markdown report (default reports/latest.md)
  * prints a table and one alert line per failed target
  * exits 1 if ANY target failed  (so cron / GitHub Actions / n8n show a failure)

Run:  python monitor.py --config targets.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_target(target: dict, timeout: float) -> dict:
    url = target["url"]
    start = time.perf_counter()
    status = None
    error = ""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ds-ml-reference-health-monitor/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            status = response.status
    except urllib.error.HTTPError as exc:
        status = exc.code
        error = f"HTTP {exc.code}"
    except Exception as exc:  # network error, timeout, DNS
        error = type(exc).__name__ + (f": {exc}" if str(exc) else "")
    latency_ms = (time.perf_counter() - start) * 1000

    expect = int(target.get("expect_status", 200))
    max_latency = target.get("max_latency_ms")
    ok = status == expect and (max_latency is None or latency_ms <= max_latency)
    if status == expect and max_latency is not None and latency_ms > max_latency:
        error = f"slow: {latency_ms:.0f} ms > {max_latency} ms"
    elif status == expect:
        error = ""

    return {
        "name": target["name"],
        "url": url,
        "status": status if status is not None else "ERR",
        "latency_ms": round(latency_ms, 1),
        "ok": ok,
        "detail": error or "ok",
    }


def render_report(results: list[dict], checked_at: str, timeout: float) -> str:
    lines = [
        "# Health monitor report",
        "",
        f"- Checked at (UTC): {checked_at}",
        f"- Timeout per target: {timeout} s",
        f"- Result: {sum(r['ok'] for r in results)}/{len(results)} targets healthy",
        "",
        "| Target | URL | Status | Latency (ms) | Result | Detail |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        lines.append(
            f"| {r['name']} | {r['url']} | {r['status']} | {r['latency_ms']} | {'✅ OK' if r['ok'] else '❌ FAIL'} | {r['detail']} |"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check URLs listed in a JSON config and report health.")
    parser.add_argument("--config", type=Path, default=ROOT / "targets.json")
    parser.add_argument("--report", type=Path, default=ROOT / "reports" / "latest.md")
    parser.add_argument("--timeout", type=float, default=15.0)
    args = parser.parse_args(argv)

    if not args.config.exists():
        print(f"config not found: {args.config}", file=sys.stderr)
        return 2
    try:
        targets = json.loads(args.config.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"invalid JSON in {args.config}: {exc}", file=sys.stderr)
        return 2
    if not isinstance(targets, list) or not targets:
        print("config must be a non-empty JSON list of targets", file=sys.stderr)
        return 2

    results = [check_target(t, args.timeout) for t in targets]
    checked_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    report = render_report(results, checked_at, args.timeout)

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(report, encoding="utf-8")

    for r in results:
        mark = "OK  " if r["ok"] else "FAIL"
        print(f"[{mark}] {r['name']:<14} status={r['status']:<4} latency={r['latency_ms']:>7} ms  {r['detail']}")
    print(f"wrote {args.report}")

    failed = [r for r in results if not r["ok"]]
    if failed:
        print(f"ALERT: {len(failed)} target(s) failed: {', '.join(r['name'] for r in failed)}", file=sys.stderr)
        return 1
    print("all targets healthy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
