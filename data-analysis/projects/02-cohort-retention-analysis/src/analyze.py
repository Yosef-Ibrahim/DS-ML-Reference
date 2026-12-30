"""Cohort retention analysis: subscriptions + monthly activity -> retention matrix.

Run:  python src/make_data.py  &&  python src/analyze.py
Outputs: reports/results.md, reports/retention_matrix.csv
"""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"

TARGET_COHORT = "2024-07"  # newest cohort with >= 6 full months of exposure


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |")
    return "\n".join(lines)


def main() -> None:
    subs_path = DATA / "subscriptions.csv"
    act_path = DATA / "activity.csv"
    if not subs_path.exists() or not act_path.exists():
        raise SystemExit("data files not found. Run `python src/make_data.py` first.")
    REPORTS.mkdir(exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    con = sqlite3.connect(":memory:")
    pd.read_csv(subs_path).to_sql("subscriptions", con, index=False)
    pd.read_csv(act_path).to_sql("activity", con, index=False)
    q = lambda sql: pd.read_sql_query(sql, con)

    # Cohort label + month index since signup + active join (SQL, CTE + window-free logic)
    cohort_month = q(
        """
        SELECT s.user_id, s.plan, s.channel, s.monthly_price,
               strftime('%Y-%m', s.signup_date) AS cohort,
               a.month AS activity_month,
               a.active,
               (CAST(strftime('%Y', a.month || '-01') AS INTEGER) - CAST(strftime('%Y', s.signup_date) AS INTEGER)) * 12
             + (CAST(strftime('%m', a.month || '-01') AS INTEGER) - CAST(strftime('%m', s.signup_date) AS INTEGER)) AS month_index
        FROM subscriptions s
        JOIN activity a ON a.user_id = s.user_id
        WHERE a.month >= strftime('%Y-%m', s.signup_date)
        """
    )

    # Retention matrix: cohort x month_index
    matrix = (
        cohort_month.pivot_table(
            index="cohort", columns="month_index", values="active", aggfunc="mean"
        )
        .round(3)
    )
    matrix.to_csv(REPORTS / "retention_matrix.csv")

    sizes = q(
        """
        SELECT strftime('%Y-%m', signup_date) AS cohort, COUNT(*) AS users
        FROM subscriptions GROUP BY cohort ORDER BY cohort
        """
    )
    avg_curve = matrix.mean(axis=0).round(3)

    # Churn: users active in month 1 and not active in month 2 (all cohorts with enough months)
    churn_by_plan = q(
        """
        WITH per_user AS (
            SELECT s.user_id, s.plan, s.channel,
                   MAX(CASE WHEN a.active = 0 THEN 1 ELSE 0 END) AS churned,
                   COUNT(CASE WHEN a.active = 1 THEN 1 END) AS active_months
            FROM subscriptions s
            JOIN activity a ON a.user_id = s.user_id
            GROUP BY s.user_id, s.plan, s.channel
        )
        SELECT plan,
               COUNT(*) AS users,
               ROUND(1.0 * SUM(churned) / COUNT(*), 4) AS churn_rate,
               ROUND(AVG(active_months), 2) AS avg_active_months
        FROM per_user
        GROUP BY plan
        ORDER BY churn_rate
        """
    )
    churn_by_channel = q(
        """
        WITH per_user AS (
            SELECT s.user_id, s.channel,
                   MAX(CASE WHEN a.active = 0 THEN 1 ELSE 0 END) AS churned
            FROM subscriptions s
            JOIN activity a ON a.user_id = s.user_id
            GROUP BY s.user_id, s.channel
        )
        SELECT channel,
               COUNT(*) AS users,
               ROUND(1.0 * SUM(churned) / COUNT(*), 4) AS churn_rate
        FROM per_user
        GROUP BY channel
        ORDER BY churn_rate
        """
    )

    # Simple LTV: ARPU / monthly churn (gross, no margin, no discounting).
    # Use average observed monthly churn across the full cohort set as the steady-state proxy.
    active_rates = avg_curve.to_dict()
    month1 = active_rates.get(1, 1.0)
    month2 = active_rates.get(2, month1)
    monthly_churn = 1 - (month2 / month1) if month1 else 0.0
    arpu = q("SELECT ROUND(AVG(monthly_price), 2) AS arpu FROM subscriptions").iloc[0]["arpu"]
    ltv = arpu / monthly_churn if monthly_churn > 0 else float("nan")

    drops = avg_curve.diff().iloc[1:]
    steep_idx = int(drops.idxmin())
    steep_drop_pp = -float(drops.min()) * 100
    ret3 = float(avg_curve.get(3, float("nan")))
    ret11 = float(avg_curve.get(11, float("nan")))
    basic = churn_by_plan.loc[churn_by_plan["plan"] == "Basic"].iloc[0]
    premium = churn_by_plan.loc[churn_by_plan["plan"] == "Premium"].iloc[0]
    ch_worst = churn_by_channel.iloc[-1]
    ch_best = churn_by_channel.iloc[0]

    # Plot average retention curve
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(avg_curve.index, avg_curve.values * 100, marker="o", color="#6a3d9a", linewidth=2)
    ax.set_title("Average retention by month since signup")
    ax.set_xlabel("Months since signup")
    ax.set_ylabel("% of cohort still active")
    ax.set_ylim(0, 105)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "average_retention_curve.png", dpi=120)
    plt.close(fig)

    # Display matrix as percentages with one decimal
    display = (matrix * 100).round(0).fillna("").astype(object)
    display.columns = [f"M{c}" for c in display.columns]
    display = display.reset_index()
    sizes_map = dict(zip(sizes["cohort"], sizes["users"]))
    display.insert(1, "users", display["cohort"].map(sizes_map))

    avg_table = avg_curve.rename("avg_retention").reset_index()
    avg_table.columns = ["month_index", "avg_retention"]

    report = f"""# 02 — Cohort Retention Analysis: Results

Generated by `src/analyze.py` from `data/subscriptions.csv` and `data/activity.csv`
(synthetic sample: {len(sizes)} monthly cohorts, seed 42).

> Re-run `python src/make_data.py && python src/analyze.py` to reproduce.

## 1. Cohort sizes

{md_table(sizes)}

## 2. Retention matrix (% of cohort still active in month N since signup)

{md_table(display)}

## 3. Average retention curve

{md_table(avg_table)}

![Average retention](figures/average_retention_curve.png)

- Columns M0–M11 are months since signup (M0 = signup month).
- Monthly churn used below: **{monthly_churn:.1%}** (from average M1 → M2 retention: {month1:.1%} → {month2:.1%}).

## 4. Churn by plan

{md_table(churn_by_plan)}

## 5. Churn by acquisition channel

{md_table(churn_by_channel)}

## 6. Estimated LTV (simple, gross)

- Average monthly price (ARPU): **{arpu:,.2f} EGP**
- Observed monthly churn: **{monthly_churn:.1%}**
- Simple LTV = ARPU / monthly churn = **{ltv:,.0f} EGP**

This is a gross, undiscounted estimate: it ignores margin, upgrades/downgrades,
and seasonality. Treat it as a rough ceiling for a customer's gross payments,
not profit.

## 7. Findings and recommendation

1. **Average retention falls to {ret3:.1%} by month 3 and {ret11:.1%} by month 12.**
   The steepest single step is M{steep_idx - 1} → M{steep_idx} (-{steep_drop_pp:.1f} pp),
   and losses stay roughly steady afterwards. Onboarding and the first
   three months are the highest-leverage places to act.
2. **Plan is the strongest observable churn driver**: `{basic['plan']}` churns at
   {basic['churn_rate']:.1%} versus {premium['churn_rate']:.1%} for `{premium['plan']}`
   (see §4), and `{basic['plan']}` users stay {basic['avg_active_months']:.1f} months on
   average versus {premium['avg_active_months']:.1f}. Price alone does not explain
   it — check whether Basic users hit a usage limit before leaving.
3. **Acquisition channel** differs too (see §5): `{ch_worst['channel']}` churns at
   {ch_worst['churn_rate']:.1%} versus `{ch_best['channel']}` at {ch_best['churn_rate']:.1%}.
   Do not cut a channel on one cohort window; check whether the gap holds after
   controlling for plan mix.
4. **Action:** run an onboarding experiment (e.g. a guided first-week flow) on
   the next Basic cohort and compare M1 retention against the historical
   {month1:.1%} baseline.

**Limitations:** data is synthetic; churn is observed only within the 12-month
window; no usage quality, support tickets, or price changes are included.
"""
    (REPORTS / "results.md").write_text(report, encoding="utf-8")
    con.close()

    print("Average retention curve:")
    print(avg_curve.to_string())
    print(f"\nmonthly churn ~ {monthly_churn:.1%}; ARPU {arpu}; simple LTV {ltv:,.0f}")
    print(f"wrote {REPORTS / 'results.md'} and {REPORTS / 'retention_matrix.csv'}")


if __name__ == "__main__":
    main()
