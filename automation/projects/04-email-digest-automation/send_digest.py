"""Build a KPI email digest from a CSV and send it by SMTP — or dry-run it.

Dry-run (default) never touches the network: it writes the HTML preview and a
complete .eml message file so you can open the email in a mail client.

Send mode reads configuration from environment variables only:
  SMTP_HOST, SMTP_PORT (default 587), SMTP_USER, SMTP_PASSWORD,
  MAIL_FROM, MAIL_TO (comma-separated)

Examples:
  python send_digest.py --dry-run
  python send_digest.py --send
"""
from __future__ import annotations

import argparse
import os
import smtplib
import sys
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
ALERT_REVENUE_DROP_PCT = -10.0  # alert if revenue falls more than 10% MoM
ALERT_RETURN_RATE = 0.10        # alert if return rate is above 10%


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |")
    return "\n".join(lines)


def build_digest(df: pd.DataFrame) -> dict:
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.strftime("%Y-%m")
    months = sorted(df["month"].unique())
    if len(months) < 2:
        raise ValueError("need at least two months of data to compare")
    current, previous = months[-1], months[-2]

    cur = df[df["month"] == current]
    prev = df[df["month"] == previous]

    def metrics(sub: pd.DataFrame) -> dict:
        return {
            "orders": len(sub),
            "revenue": float(sub["revenue"].sum()),
            "net_revenue": float(sub["revenue"].where(sub["returned"] == 0, 0).sum()),
            "return_rate": float(sub["returned"].mean()),
        }

    cur_m, prev_m = metrics(cur), metrics(prev)
    rev_change_pct = (cur_m["net_revenue"] - prev_m["net_revenue"]) / prev_m["net_revenue"] * 100

    by_cat = (
        cur.assign(net_revenue=cur["revenue"].where(cur["returned"] == 0, 0.0))
        .groupby("category")
        .agg(orders=("order_id", "count"), net_revenue=("net_revenue", "sum"), returns=("returned", "sum"))
        .reset_index()
        .assign(return_rate=lambda d: (d["returns"] / d["orders"]).round(3))
        .sort_values("net_revenue", ascending=False)
        .round(2)
    )

    alerts = []
    if rev_change_pct <= ALERT_REVENUE_DROP_PCT:
        alerts.append(f"Net revenue fell {abs(rev_change_pct):.1f}% month over month (threshold {ALERT_REVENUE_DROP_PCT}%).")
    if cur_m["return_rate"] > ALERT_RETURN_RATE:
        alerts.append(f"Return rate is {cur_m['return_rate']:.1%} (threshold {ALERT_RETURN_RATE:.0%}).")
    if not alerts:
        alerts.append("No threshold breached.")

    return {
        "month": current,
        "previous_month": previous,
        "current": cur_m,
        "previous": prev_m,
        "rev_change_pct": rev_change_pct,
        "by_category": by_cat,
        "alerts": alerts,
    }


def render_html(d: dict) -> str:
    direction = "up" if d["rev_change_pct"] >= 0 else "down"
    color = "#1e7e34" if d["rev_change_pct"] >= 0 else "#c0392b"
    cat_rows = "".join(
        f"<tr><td style='padding:6px 10px;border-bottom:1px solid #eee'>{r.category}</td>"
        f"<td style='padding:6px 10px;border-bottom:1px solid #eee;text-align:right'>{int(r.orders)}</td>"
        f"<td style='padding:6px 10px;border-bottom:1px solid #eee;text-align:right'>{r.net_revenue:,.2f}</td>"
        f"<td style='padding:6px 10px;border-bottom:1px solid #eee;text-align:right'>{r.return_rate:.1%}</td></tr>"
        for r in d["by_category"].itertuples(index=False)
    )
    alert_items = "".join(f"<li>{a}</li>" for a in d["alerts"])
    cur, prev = d["current"], d["previous"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>Monthly KPI digest — {d['month']}</title></head>
<body style="font-family: Arial, Helvetica, sans-serif; color:#222; max-width:640px; margin:0 auto; padding:16px">
  <h2 style="margin:0 0 4px">Monthly KPI digest — {d['month']}</h2>
  <p style="color:#666; margin:0 0 16px">Compared with {d['previous_month']}</p>
  <table style="border-collapse:collapse; width:100%; margin-bottom:16px">
    <tr>
      <td style="padding:8px; border:1px solid #ddd"><b>Net revenue</b><br>{cur['net_revenue']:,.2f} EGP</td>
      <td style="padding:8px; border:1px solid #ddd"><b>Change vs {d['previous_month']}</b><br><span style="color:{color}">{d['rev_change_pct']:+.1f}% ({direction})</span></td>
      <td style="padding:8px; border:1px solid #ddd"><b>Orders</b><br>{cur['orders']} (prev {prev['orders']})</td>
      <td style="padding:8px; border:1px solid #ddd"><b>Return rate</b><br>{cur['return_rate']:.1%}</td>
    </tr>
  </table>
  <h3 style="margin:0 0 8px">Category performance</h3>
  <table style="border-collapse:collapse; width:100%; margin-bottom:16px; font-size:14px">
    <tr style="background:#f2f2f2">
      <th style="padding:6px 10px; text-align:left">Category</th>
      <th style="padding:6px 10px; text-align:right">Orders</th>
      <th style="padding:6px 10px; text-align:right">Net revenue (EGP)</th>
      <th style="padding:6px 10px; text-align:right">Return rate</th>
    </tr>
    {cat_rows}
  </table>
  <h3 style="margin:0 0 8px">Alerts</h3>
  <ul>{alert_items}</ul>
  <p style="color:#888; font-size:12px; margin-top:24px">Generated automatically from data/orders.csv. Check the numbers before acting on them.</p>
</body>
</html>
"""


def render_text(d: dict) -> str:
    lines = [
        f"Monthly KPI digest — {d['month']} (vs {d['previous_month']})",
        f"Net revenue: {d['current']['net_revenue']:,.2f} EGP ({d['rev_change_pct']:+.1f}% MoM)",
        f"Orders: {d['current']['orders']} (prev {d['previous']['orders']})",
        f"Return rate: {d['current']['return_rate']:.1%}",
        "",
        md_table(d["by_category"]),
        "",
        "Alerts:",
        *[f"- {a}" for a in d["alerts"]],
    ]
    return "\n".join(lines)


def build_message(d: dict, mail_from: str, mail_to: list[str], html: str, text: str) -> EmailMessage:
    msg = EmailMessage()
    msg["Subject"] = f"Monthly KPI digest — {d['month']}: {d['rev_change_pct']:+.1f}% net revenue"
    msg["From"] = mail_from
    msg["To"] = ", ".join(mail_to)
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain="ds-ml-reference.local")
    msg.set_content(text)
    msg.add_alternative(html, subtype="html")
    return msg


def send_message(msg: EmailMessage) -> None:
    host = os.environ.get("SMTP_HOST")
    port = int(os.environ.get("SMTP_PORT", "587"))
    user = os.environ.get("SMTP_USER")
    password = os.environ.get("SMTP_PASSWORD")
    missing = [k for k, v in {"SMTP_HOST": host, "SMTP_USER": user, "SMTP_PASSWORD": password}.items() if not v]
    if missing:
        raise RuntimeError(f"missing environment variables for --send: {', '.join(missing)}")
    with smtplib.SMTP(host, port, timeout=30) as server:
        server.starttls()
        server.login(user, password)
        server.send_message(msg)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Send (or dry-run) a monthly KPI email digest.")
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "orders.csv")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="write .eml + .html preview, no network (default)")
    mode.add_argument("--send", action="store_true", help="send by SMTP using environment variables")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "reports")
    args = parser.parse_args(argv)

    if not args.data.exists():
        logging_msg = f"data file not found: {args.data}. Run `python make_data.py` first."
        print(logging_msg, file=sys.stderr)
        return 1

    df = pd.read_csv(args.data)
    digest = build_digest(df)
    html = render_html(digest)
    text = render_text(digest)

    mail_from = os.environ.get("MAIL_FROM", "reports@example.com")
    mail_to = [a.strip() for a in os.environ.get("MAIL_TO", "owner@example.com").split(",") if a.strip()]
    msg = build_message(digest, mail_from, mail_to, html, text)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    eml_path = args.out_dir / "digest.eml"
    html_path = args.out_dir / "digest.html"
    eml_path.write_bytes(bytes(msg))
    html_path.write_text(html, encoding="utf-8")

    print(text)
    print(f"\nwrote preview: {html_path}")
    print(f"wrote email:   {eml_path} (subject: {msg['Subject']})")

    if args.send:
        try:
            send_message(msg)
        except Exception as exc:
            print(f"send failed: {exc}", file=sys.stderr)
            return 1
        print(f"sent to: {', '.join(mail_to)}")
    else:
        print("dry-run: nothing was sent. Use --send with SMTP_* env vars to send.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
