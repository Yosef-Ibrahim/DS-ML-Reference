"""Event funnel analysis: sessions -> steps -> drop-off -> segments.

Run:  python src/make_data.py  &&  python src/analyze.py
Outputs: reports/results.md, reports/figures/funnel.png
"""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "events.csv"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"

STEPS = ["view_home", "view_product", "add_to_cart", "start_checkout", "purchase"]


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |")
    return "\n".join(lines)


def funnel_sql(extra_where: str = "", group_col: str | None = None) -> pd.DataFrame:
    if group_col:
        sql = f"""
        WITH steps AS (
            SELECT {group_col}, event, COUNT(DISTINCT session_id) AS sessions
            FROM events
            WHERE 1 {extra_where}
            GROUP BY {group_col}, event
        )
        SELECT {group_col},
               MAX(CASE WHEN event = 'view_home'      THEN sessions ELSE 0 END) AS view_home,
               MAX(CASE WHEN event = 'view_product'   THEN sessions ELSE 0 END) AS view_product,
               MAX(CASE WHEN event = 'add_to_cart'    THEN sessions ELSE 0 END) AS add_to_cart,
               MAX(CASE WHEN event = 'start_checkout' THEN sessions ELSE 0 END) AS start_checkout,
               MAX(CASE WHEN event = 'purchase'       THEN sessions ELSE 0 END) AS purchase
        FROM steps
        GROUP BY {group_col}
        ORDER BY {group_col}
        """
    else:
        sql = f"""
        SELECT COUNT(DISTINCT CASE WHEN event = 'view_home'      THEN session_id END) AS view_home,
               COUNT(DISTINCT CASE WHEN event = 'view_product'   THEN session_id END) AS view_product,
               COUNT(DISTINCT CASE WHEN event = 'add_to_cart'    THEN session_id END) AS add_to_cart,
               COUNT(DISTINCT CASE WHEN event = 'start_checkout' THEN session_id END) AS start_checkout,
               COUNT(DISTINCT CASE WHEN event = 'purchase'       THEN session_id END) AS purchase
        FROM events
        WHERE 1 {extra_where}
        """
    return pd.read_sql_query(sql, con)  # noqa: F821


def add_rates(width: pd.DataFrame) -> pd.DataFrame:
    out = width.copy()
    for i, step in enumerate(STEPS):
        if i == 0:
            continue
        prev = STEPS[i - 1]
        out[f"{step}_rate"] = (out[step] / out[prev]).round(4)
    out["overall_rate"] = (out["purchase"] / out["view_home"]).round(4)
    return out


def main() -> None:
    if not DATA.exists():
        raise SystemExit("data/events.csv not found. Run `python src/make_data.py` first.")
    REPORTS.mkdir(exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    con = sqlite3.connect(":memory:")
    pd.read_csv(DATA).to_sql("events", con, index=False)
    globals()["con"] = con

    overall_w = funnel_sql()
    overall = add_rates(overall_w)

    # Long-format funnel table with drop-off vs previous step
    n = overall_w.iloc[0]
    funnel_rows = []
    for i, step in enumerate(STEPS):
        sessions = int(n[step])
        if i == 0:
            step_rate, drop = 1.0, 0
        else:
            prev_step = STEPS[i - 1]
            step_rate = sessions / int(n[prev_step])
            drop = int(n[prev_step]) - sessions
        funnel_rows.append(
            {
                "step": step,
                "sessions": sessions,
                "step_conversion": f"{step_rate:.1%}",
                "dropped_vs_prev": drop,
                "pct_of_top": f"{sessions / int(n['view_home']):.1%}",
            }
        )
    funnel = pd.DataFrame(funnel_rows)

    # Segments: device and channel
    by_device = add_rates(funnel_sql(group_col="device")).rename(columns={"device": "segment"})
    by_channel = add_rates(funnel_sql(group_col="channel")).rename(columns={"channel": "segment"})

    def seg_table(df: pd.DataFrame) -> pd.DataFrame:
        return df[
            [
                "segment",
                "view_home",
                "purchase",
                "purchase_rate",
                "overall_rate",
                "start_checkout_rate",
            ]
        ].assign(
            purchase_rate=lambda d: (d["purchase_rate"] * 100).round(1),
            overall_rate=lambda d: (d["overall_rate"] * 100).round(1),
            start_checkout_rate=lambda d: (d["start_checkout_rate"] * 100).round(1),
        )

    seg_device = seg_table(by_device)
    seg_channel = seg_table(by_channel)

    # Country view + time from view_home to purchase (pandas / SQL)
    by_country = pd.read_sql_query(
        """
        WITH per_session AS (
            SELECT session_id,
                   MIN(CASE WHEN event = 'view_home' THEN event_time END) AS t_start,
                   MAX(CASE WHEN event = 'purchase' THEN event_time END) AS t_purchase,
                   MAX(CASE WHEN event = 'purchase' THEN 1 ELSE 0 END) AS purchased,
                   MAX(device) AS device,
                   MAX(channel) AS channel,
                   MAX(country) AS country
            FROM events
            GROUP BY session_id
        )
        SELECT country,
               COUNT(*) AS sessions,
               ROUND(1.0 * SUM(purchased) / COUNT(*), 4) AS conversion_rate
        FROM per_session
        GROUP BY country
        ORDER BY conversion_rate DESC
        """,
        con,
    )
    by_country["conversion_rate"] = (by_country["conversion_rate"] * 100).round(1)

    timing = pd.read_sql_query(
        """
        WITH per_session AS (
            SELECT session_id,
                   MIN(CASE WHEN event = 'view_home' THEN event_time END) AS t_start,
                   MAX(CASE WHEN event = 'purchase' THEN event_time END) AS t_purchase
            FROM events
            GROUP BY session_id
            HAVING MAX(CASE WHEN event = 'purchase' THEN 1 ELSE 0 END) = 1
        )
        SELECT ROUND((julianday(t_purchase) - julianday(t_start)) * 24 * 60, 1) AS minutes
        FROM per_session
        """,
        con,
    )["minutes"]
    median_minutes = timing.median()

    # Chart
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(
        [s.replace("_", " ") for s in STEPS][::-1],
        [int(n[s]) for s in STEPS][::-1],
        color="#c0392b",
    )
    ax.set_title("Sessions reaching each funnel step")
    ax.set_xlabel("Sessions")
    for idx, s in enumerate(STEPS[::-1]):
        ax.text(int(n[s]) + 30, idx, f"{int(n[s]):,}", va="center", fontsize=9)
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "funnel.png", dpi=120)
    plt.close(fig)

    worst_step = funnel.iloc[1:].assign(rate=lambda d: d["step_conversion"].str.rstrip("%").astype(float))
    worst_idx = int(worst_step["rate"].idxmin())
    worst = funnel.loc[worst_idx]
    prev_step_name = STEPS[worst_idx - 1]
    top_device = seg_device.sort_values("purchase_rate", ascending=False).iloc[0]
    low_device = seg_device.sort_values("purchase_rate").iloc[0]
    top_channel = seg_channel.sort_values("purchase_rate", ascending=False).iloc[0]
    best_overall_channel = seg_channel.sort_values("overall_rate", ascending=False).iloc[0]

    report = f"""# 04 — Funnel Conversion Analysis: Results

Generated by `src/analyze.py` from `data/events.csv`
(synthetic sample: {pd.read_csv(DATA)['session_id'].nunique():,} sessions, seed 42).

> Re-run `python src/make_data.py && python src/analyze.py` to reproduce.

## 1. Overall funnel (session-level)

{md_table(funnel)}

- Overall view_home → purchase conversion: **{funnel.iloc[-1]['pct_of_top']}** ({int(n['purchase']):,} of {int(n['view_home']):,} sessions).
- Largest step drop: **{prev_step_name} → {worst['step']}** ({worst['step_conversion']} continue, {int(worst['dropped_vs_prev']):,} sessions lost).

![Funnel](figures/funnel.png)

## 2. By device

{md_table(seg_device)}

## 3. By channel

{md_table(seg_channel)}

## 4. By country

{md_table(by_country)}

## 5. Speed to purchase

- Median time from first product page (view_home) to purchase: **{median_minutes:.1f} minutes** among purchasing sessions.
- Slow checkouts can show up as drop-off: users often start checkout on mobile and finish later on another device. Session-level funnels undercount cross-device purchases; a user-level funnel would catch those.

## 6. Findings and recommendation

1. **Biggest leak is `{prev_step_name}` → `{worst['step']}`**: only {worst['step_conversion']} continue, so {int(worst['dropped_vs_prev']):,} sessions are lost at this step. Fix this step before spending more on traffic.
2. **{low_device['segment']} converts {low_device['purchase_rate']}% through the funnel vs {top_device['segment']} {top_device['purchase_rate']}%** (overall: {low_device['overall_rate']}% vs {top_device['overall_rate']}%). The mobile checkout experience is the likely cause; validate with usability sessions before redesigning.
3. **{top_channel['segment']} has the best cart-to-purchase rate** ({top_channel['purchase_rate']}%) while **{best_overall_channel['segment']} converts best end-to-end** ({best_overall_channel['overall_rate']}%). Traffic quality differs by channel; compare channel mix before shifting budget.
4. **Action:** run one focused change on the weakest step (e.g. fewer form fields in `start_checkout` on mobile), then compare step conversion on a matched time window with the same funnel SQL.

**Limitations:** synthetic data; the funnel counts sessions, not users, so cross-device
purchases are missed; no revenue, no repeat visits; no significance testing on
segment differences.
"""
    (REPORTS / "results.md").write_text(report, encoding="utf-8")
    con.close()

    print(funnel.to_string(index=False))
    print(f"\nLargest drop: {worst['step']} ({worst['step_conversion']} continue)")
    print(f"wrote {REPORTS / 'results.md'} and {FIGURES / 'funnel.png'}")


if __name__ == "__main__":
    main()
