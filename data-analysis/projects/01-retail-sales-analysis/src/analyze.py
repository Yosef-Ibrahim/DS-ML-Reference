"""Retail sales analysis: load CSV -> SQLite -> SQL questions -> report.

Run:  python src/make_data.py  &&  python src/analyze.py
Outputs: reports/results.md, reports/kpi_summary.csv, reports/figures/*.png
"""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "orders.csv"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |")
    return "\n".join(lines)


def main() -> None:
    if not DATA.exists():
        raise SystemExit("data/orders.csv not found. Run `python src/make_data.py` first.")
    REPORTS.mkdir(exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(DATA, parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.strftime("%Y-%m")

    con = sqlite3.connect(":memory:")
    df.to_sql("orders", con, index=False)
    q = lambda sql: pd.read_sql_query(sql, con)

    # 1. Headline KPIs
    kpis = q(
        """
        SELECT
            COUNT(*)                                   AS orders,
            COUNT(DISTINCT customer_id)                AS customers,
            ROUND(SUM(gross_revenue), 2)              AS gross_revenue,
            ROUND(SUM(CASE WHEN returned = 1 THEN gross_revenue ELSE 0 END), 2) AS returned_value,
            ROUND(SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END), 2) AS net_revenue,
            ROUND(1.0 * SUM(returned) / COUNT(*), 4)   AS return_rate
        FROM orders
        """
    )
    kpis["aov"] = (kpis["gross_revenue"] / kpis["orders"]).round(2)

    # 2. Monthly revenue with month-over-month growth (window function)
    monthly = q(
        """
        WITH m AS (
            SELECT month,
                   ROUND(SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END), 2) AS net_revenue,
                   COUNT(*) AS orders
            FROM orders
            GROUP BY month
        )
        SELECT month, net_revenue, orders,
               LAG(net_revenue) OVER (ORDER BY month) AS prev_month,
               ROUND(100.0 * (net_revenue - LAG(net_revenue) OVER (ORDER BY month))
                     / LAG(net_revenue) OVER (ORDER BY month), 1) AS mom_pct
        FROM m
        ORDER BY month
        """
    )

    # 3. Category performance
    by_cat = q(
        """
        SELECT category,
               COUNT(*) AS orders,
               ROUND(SUM(gross_revenue), 2) AS gross_revenue,
               ROUND(SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END), 2) AS net_revenue,
               ROUND(AVG(gross_revenue), 2) AS aov,
               ROUND(1.0 * SUM(returned) / COUNT(*), 4) AS return_rate
        FROM orders
        GROUP BY category
        ORDER BY net_revenue DESC
        """
    )

    # 4. Region and channel split
    by_region = q(
        """
        SELECT region,
               COUNT(*) AS orders,
               ROUND(SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END), 2) AS net_revenue,
               ROUND(100.0 * SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END)
                     / (SELECT SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END) FROM orders), 1) AS share_pct
        FROM orders
        GROUP BY region
        ORDER BY net_revenue DESC
        """
    )
    by_channel = q(
        """
        SELECT channel,
               COUNT(*) AS orders,
               ROUND(SUM(CASE WHEN returned = 0 THEN gross_revenue ELSE 0 END), 2) AS net_revenue,
               ROUND(AVG(CASE WHEN returned = 0 THEN gross_revenue END), 2) AS net_aov
        FROM orders
        GROUP BY channel
        ORDER BY net_revenue DESC
        """
    )

    # 5. Return rate by discount band
    by_discount = q(
        """
        SELECT discount_pct,
               COUNT(*) AS orders,
               ROUND(1.0 * SUM(returned) / COUNT(*), 4) AS return_rate,
               ROUND(SUM(CASE WHEN returned = 1 THEN gross_revenue ELSE 0 END), 2) AS returned_value
        FROM orders
        GROUP BY discount_pct
        ORDER BY discount_pct
        """
    )

    # 6. Repeat customers
    repeat = q(
        """
        WITH per_customer AS (
            SELECT customer_id, COUNT(*) AS orders
            FROM orders
            GROUP BY customer_id
        )
        SELECT COUNT(*) AS customers,
               SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
               ROUND(1.0 * SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS repeat_rate,
               ROUND(AVG(orders), 2) AS orders_per_customer
        FROM per_customer
        """
    )

    # Top growth month / worst month
    best = monthly.loc[monthly["mom_pct"].idxmax()]
    worst = monthly.loc[monthly["mom_pct"].idxmin()]

    top_cat = by_cat.iloc[0]
    top_region = by_region.iloc[0]
    worst_ret_cat = by_cat.sort_values("return_rate", ascending=False).iloc[0]
    best_ret_cat = by_cat.sort_values("return_rate").iloc[0]
    disc_worst = by_discount.sort_values("return_rate", ascending=False).iloc[0]
    disc_zero = by_discount.loc[by_discount["discount_pct"] == 0].iloc[0]

    # Charts
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(monthly["month"], monthly["net_revenue"], marker="o", color="#1f5aa8", linewidth=2)
    ax.set_title("Net revenue by month (EGP)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Net revenue")
    ax.tick_params(axis="x", rotation=60)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "monthly_net_revenue.png", dpi=120)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(by_cat["category"], by_cat["net_revenue"], color="#2e8b57")
    ax.set_title("Net revenue by category (EGP)")
    ax.set_ylabel("Net revenue")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIGURES / "net_revenue_by_category.png", dpi=120)
    plt.close(fig)

    # KPI file
    flat = kpis.iloc[0].to_dict()
    pd.DataFrame([flat]).to_csv(REPORTS / "kpi_summary.csv", index=False)

    report = f"""# 01 — Retail Sales Analysis: Results

Generated by `src/analyze.py` from `data/orders.csv`
(synthetic sample: {len(df)} orders, {df['order_date'].min():%Y-%m-%d} to {df['order_date'].max():%Y-%m-%d}, seed 42).

> Re-run `python src/make_data.py && python src/analyze.py` to reproduce every number.

## 1. Headline KPIs

{md_table(kpis[["orders", "customers", "gross_revenue", "returned_value", "net_revenue", "return_rate", "aov"]])}

**Definitions:** `gross_revenue = SUM(quantity * unit_price * (1 - discount_pct/100))`,
`net_revenue = gross_revenue` of non-returned orders, `aov = gross_revenue / orders`,
`return_rate = returned orders / orders`.

## 2. Monthly net revenue and MoM growth

{md_table(monthly)}

- Best MoM month: **{best['month']}** ({best['mom_pct']:+.1f}% vs previous month).
- Worst MoM month: **{worst['month']}** ({worst['mom_pct']:+.1f}% vs previous month).

![Monthly net revenue](figures/monthly_net_revenue.png)

## 3. Category performance

{md_table(by_cat)}

**Finding:** `{top_cat['category']}` is the largest net-revenue category
({top_cat['net_revenue']:,.2f} EGP) with a return rate of {top_cat['return_rate']:.1%}.
Check the return-rate column: the highest revenue category is not automatically
the healthiest one.

![Net revenue by category](figures/net_revenue_by_category.png)

## 4. Region and channel split

{md_table(by_region)}

{top_region['region']} contributes {top_region['share_pct']}% of net revenue across
{int(top_region['orders'])} orders.

{md_table(by_channel)}

## 5. Return rate by discount band

{md_table(by_discount)}

**Finding:** return rate ranges from {by_discount['return_rate'].min():.1%} to
{by_discount['return_rate'].max():.1%} across discount bands (0% discount:
{disc_zero['return_rate']:.1%}). There is no steady "more discount, more returns"
pattern here, so this table does not show that discounts cause returns; treat it
as raw association (category mix also differs between bands).

## 6. Repeat customers

{md_table(repeat)}

## 7. Recommendation (one page)

1. **{top_region['region']} is the core market** ({top_region['share_pct']}% of net
   revenue). Protect it; treat other regions as expansion bets.
2. **Return rate is highest in `{worst_ret_cat['category']}`**
   ({worst_ret_cat['return_rate']:.1%}, vs {best_ret_cat['return_rate']:.1%} in
   `{best_ret_cat['category']}`). Before spending more to acquire orders in
   `{worst_ret_cat['category']}`, estimate the reverse-logistics cost and set a
   return-rate target; net revenue here ignores that cost.
3. **Discount bands do not explain returns** in this sample (return rate ranges
   {by_discount['return_rate'].min():.1%}–{by_discount['return_rate'].max():.1%};
   0% discount band: {disc_zero['return_rate']:.1%}). Do not cut discounts based on
   this table; check category mix first, then run a matched test.

**Limitations:** the sample is synthetic; the dataset has no cost of goods,
shipping, or marketing spend, so "net" means *after returns*, not *profit*.
Growth is not statistically tested. Replace `data/orders.csv` with a real
dataset (e.g. UCI Online Retail II) and re-run to make claims about reality.
"""
    (REPORTS / "results.md").write_text(report, encoding="utf-8")
    con.close()

    print("KPI summary:")
    print(kpis.to_string(index=False))
    print(f"\nwrote {REPORTS / 'results.md'}")
    print(f"wrote {REPORTS / 'kpi_summary.csv'}")
    print(f"wrote figures: {FIGURES / 'monthly_net_revenue.png'}, {FIGURES / 'net_revenue_by_category.png'}")


if __name__ == "__main__":
    main()
