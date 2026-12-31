"""Check the external links in the Who to follow page and Learning Resources.

Run locally:
    python scripts/check_external_links.py

In CI (GitHub Actions):
    python scripts/check_external_links.py --issue

The script reads the two Markdown files, extracts every http(s) link, requests
each one once, and prints a Markdown report. Exit code is 1 when at least one
link is broken, so a scheduled workflow turns red. Answers 403, 429 and 999 are
reported as "blocked" (bot protection: the page opens in a browser, the script
is refused) and do not fail the check.

With --issue and GITHUB_TOKEN + GITHUB_REPOSITORY set, the report is posted to
a single open GitHub issue labelled "link-check": it is created on the first
failure, updated while links stay broken, and closed when all links answer.
"""
import argparse
import concurrent.futures
import datetime
import os
import re
import sys
import time
import urllib.parse

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [
    "docs/who-to-follow.md",
    "Learning Resources/README.md",
]
URL_RE = re.compile(r"https?://[^\s<>\"'`)\]]+")
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)
BLOCKED_CODES = {403, 429, 999}
ISSUE_TITLE = "Broken external links (monthly check)"
ISSUE_LABEL = "link-check"
# Assigned and mentioned in the issue so GitHub notifies this account.
ISSUE_OWNER = "Yosef-Ibrahim"
TIMEOUT = 25


def extract_links():
    """Return {url: [file, ...]} for every external link in FILES."""
    found = {}
    for rel in FILES:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for match in URL_RE.finditer(text):
            url = match.group(0).rstrip(".,;:")
            files = found.setdefault(url, [])
            if rel not in files:
                files.append(rel)
    return found


def check_url(url):
    """Return (url, result, detail); result is ok / blocked / broken."""
    detail = ""
    for _attempt in range(2):
        try:
            resp = requests.get(
                url,
                headers={"User-Agent": USER_AGENT},
                timeout=TIMEOUT,
                allow_redirects=True,
                stream=True,
            )
            code = resp.status_code
            resp.close()
            if code in BLOCKED_CODES:
                return url, "blocked", f"HTTP {code}"
            if code < 400:
                return url, "ok", f"HTTP {code}"
            detail = f"HTTP {code}"
        except requests.RequestException as exc:
            detail = type(exc).__name__
        time.sleep(1)
    return url, "broken", detail


def build_report(results, files_by_url):
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    ok = [r for r in results if r[1] == "ok"]
    blocked = [r for r in results if r[1] == "blocked"]
    broken = [r for r in results if r[1] == "broken"]
    lines = [
        f"## External link check — {today} (UTC)",
        "",
        f"Files: {', '.join(f'`{f}`' for f in FILES)}",
        "",
        f"- Links checked: **{len(results)}**",
        f"- OK: **{len(ok)}**",
        f"- Blocked by bot protection (not a failure): **{len(blocked)}**",
        f"- Broken: **{len(broken)}**",
        "",
    ]
    if broken:
        lines += [
            "### Broken links",
            "",
            "| Link | Detail | File |",
            "|---|---|---|",
        ]
        for url, _result, detail in sorted(broken):
            files = ", ".join(f"`{f}`" for f in files_by_url.get(url, []))
            lines.append(f"| {url} | {detail} | {files} |")
        lines.append("")
        lines.append(
            "Fix the link, or replace it with a verified page. "
            "Open the page in a browser first: some sites refuse scripted requests."
        )
        lines.append("")
    if blocked:
        lines += [
            "### Blocked (opens in a browser, refused the script)",
            "",
            "| Link | Detail |",
            "|---|---|",
        ]
        for url, _result, detail in sorted(blocked):
            lines.append(f"| {url} | {detail} |")
        lines.append("")
    return "\n".join(lines), broken


def github_request(method, path, payload=None):
    repo = os.environ["GITHUB_REPOSITORY"]
    token = os.environ["GITHUB_TOKEN"]
    url = f"https://api.github.com/repos/{repo}{path}"
    resp = requests.request(
        method,
        url,
        json=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    return resp.json() if resp.content else None


def find_open_issue():
    query = urllib.parse.urlencode(
        {"state": "open", "labels": ISSUE_LABEL, "per_page": 20}
    )
    issues = github_request("GET", f"/issues?{query}")
    return next((i for i in issues if i.get("title") == ISSUE_TITLE), None)


def publish_issue(report, broken):
    """Create, update or close the single link-check issue."""
    existing = find_open_issue()
    if broken:
        body = (
            f"@{ISSUE_OWNER} the monthly link check found broken links.\n\n"
            + report
            + (
                "\n---\nThe next monthly check updates this issue. "
                "Close it manually if a link is blocked on purpose."
            )
        )
        if existing:
            github_request(
                "PATCH",
                f"/issues/{existing['number']}",
                {"body": body, "assignees": [ISSUE_OWNER]},
            )
            print(f"Updated issue #{existing['number']}.")
        else:
            issue = github_request(
                "POST",
                "/issues",
                {
                    "title": ISSUE_TITLE,
                    "body": body,
                    "labels": [ISSUE_LABEL],
                    "assignees": [ISSUE_OWNER],
                },
            )
            print(f"Opened issue #{issue['number']}.")
    elif existing:
        github_request(
            "POST",
            f"/issues/{existing['number']}/comments",
            {"body": "All checked links answer again. Closing this issue."},
        )
        github_request("PATCH", f"/issues/{existing['number']}", {"state": "closed"})
        print(f"Closed issue #{existing['number']} (all links answer).")
    else:
        print("No broken links; no issue to open.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--issue",
        action="store_true",
        help="create, update or close the link-check GitHub issue (needs GITHUB_TOKEN)",
    )
    args = parser.parse_args()

    files_by_url = extract_links()
    if not files_by_url:
        print("No external links found in:", ", ".join(FILES))
        return 0

    workers = min(8, len(files_by_url))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(check_url, sorted(files_by_url)))

    report, broken = build_report(results, files_by_url)
    print(report)

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(report + "\n")

    if args.issue and os.environ.get("GITHUB_TOKEN") and os.environ.get("GITHUB_REPOSITORY"):
        publish_issue(report, broken)
    elif args.issue:
        print("GITHUB_TOKEN / GITHUB_REPOSITORY not set; issue not touched.")

    if broken:
        print(f"FAIL: {len(broken)} broken link(s).", file=sys.stderr)
        return 1
    print("OK: all checked links answer.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
