"""Build a formatted Excel report workbook from raw sales CSVs.

Workbook structure (reports/monthly_report.xlsx):
  Summary    KPI cells as Excel formulas (SUM, AVERAGE, COUNTIF, SUMIF) over Sales
  Sales      the cleaned raw data as an Excel table (freeze header, number formats)
  ByCategory revenue, orders, return rate (computed in pandas) + bar chart
  Monthly    revenue per month (computed in pandas) + line chart

Run:  python make_data.py  &&  python build_report.py
Also writes reports/summary.txt so the KPI numbers are readable without Excel.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
HEADER_FILL = PatternFill("solid", fgColor="1F5AA8")
HEADER_FONT = Font(color="FFFFFF", bold=True)
TITLE_FONT = Font(bold=True, size=14)
MONEY_FMT = '#,##0.00'


def style_header(ws, row: int, ncols: int) -> None:
    for col in range(1, ncols + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center")


def autosize(ws, widths: dict[str, int]) -> None:
    for col_letter, width in widths.items():
        ws.column_dimensions[col_letter].width = width


def build(source: Path, out: Path, summary_txt: Path) -> dict:
    df = pd.read_csv(source, parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.strftime("%Y-%m")
    df["net_revenue"] = df["revenue"].where(df["returned"] == 0, 0.0)

    monthly = (
        df.groupby("month")
        .agg(orders=("order_id", "count"), revenue=("revenue", "sum"), net_revenue=("net_revenue", "sum"))
        .reset_index()
        .round(2)
    )
    by_cat = (
        df.groupby("category")
        .agg(orders=("order_id", "count"), revenue=("revenue", "sum"), returns=("returned", "sum"))
        .reset_index()
        .assign(return_rate=lambda d: (d["returns"] / d["orders"]).round(4))
        .sort_values("revenue", ascending=False)
        .round(2)
    )

    wb = Workbook()

    # ---------------- Sales sheet ----------------
    ws_sales = wb.active
    ws_sales.title = "Sales"
    cols = ["order_id", "order_date", "region", "category", "quantity", "unit_price", "discount_pct", "revenue", "returned", "net_revenue"]
    ws_sales.append(cols)
    style_header(ws_sales, 1, len(cols))
    for row in df[cols].itertuples(index=False):
        ws_sales.append(
            [
                row.order_id,
                row.order_date.strftime("%Y-%m-%d"),
                row.region,
                row.category,
                int(row.quantity),
                float(row.unit_price),
                int(row.discount_pct),
                float(row.revenue),
                int(row.returned),
                float(row.net_revenue),
            ]
        )
    n_rows = len(df) + 1
    for col in (6, 8, 10):
        for r in range(2, n_rows + 1):
            ws_sales.cell(row=r, column=col).number_format = MONEY_FMT
    ws_sales.freeze_panes = "A2"
    autosize(ws_sales, {"A": 12, "B": 12, "C": 14, "D": 12, "E": 10, "F": 12, "G": 12, "H": 12, "I": 10, "J": 12})

    # ---------------- Summary sheet (live formulas) ----------------
    ws = wb.create_sheet("Summary", 0)
    ws["A1"] = "Monthly Sales Report — Summary"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "All KPI cells are Excel formulas over the Sales sheet."
    kpis = [
        ("Total orders", f"=COUNTA(Sales!A2:A{n_rows})", "#,##0"),
        ("Gross revenue", f"=SUM(Sales!H2:H{n_rows})", MONEY_FMT),
        ("Net revenue (after returns)", f"=SUM(Sales!J2:J{n_rows})", MONEY_FMT),
        ("Average order value", f"=AVERAGE(Sales!H2:H{n_rows})", MONEY_FMT),
        ("Returned orders", f"=SUM(Sales!I2:I{n_rows})", "#,##0"),
        ("Return rate", f"=SUM(Sales!I2:I{n_rows})/COUNTA(Sales!A2:A{n_rows})", "0.0%"),
        ("Electronics revenue", f'=SUMIF(Sales!D2:D{n_rows},"Electronics",Sales!H2:H{n_rows})', MONEY_FMT),
        ("Cairo orders", f'=COUNTIF(Sales!C2:C{n_rows},"Cairo")', "#,##0"),
    ]
    ws.append([])
    ws.append(["KPI", "Value"])
    style_header(ws, 4, 2)
    for label, formula, fmt in kpis:
        ws.append([label, formula])
        ws.cell(row=ws.max_row, column=2).number_format = fmt
    autosize(ws, {"A": 30, "B": 18})

    # ---------------- ByCategory sheet ----------------
    ws_cat = wb.create_sheet("ByCategory")
    ws_cat["A1"] = "Revenue by category"
    ws_cat["A1"].font = TITLE_FONT
    ws_cat.append([])
    ws_cat.append(["category", "orders", "revenue", "returns", "return_rate"])
    style_header(ws_cat, 3, 5)
    for row in by_cat.itertuples(index=False):
        ws_cat.append([row.category, int(row.orders), float(row.revenue), int(row.returns), float(row.return_rate)])
    last_cat_row = ws_cat.max_row
    for r in range(4, last_cat_row + 1):
        ws_cat.cell(row=r, column=3).number_format = MONEY_FMT
        ws_cat.cell(row=r, column=5).number_format = "0.0%"
    ws_cat.conditional_formatting.add(
        f"E4:E{last_cat_row}",
        CellIsRule(operator="greaterThan", formula=["0.1"], fill=PatternFill("solid", fgColor="F8CBAD")),
    )
    autosize(ws_cat, {"A": 14, "B": 9, "C": 14, "D": 9, "E": 12})

    chart = BarChart()
    chart.title = "Revenue by category"
    chart.y_axis.title = "Revenue (EGP)"
    chart.x_axis.title = "Category"
    data = Reference(ws_cat, min_col=3, min_row=3, max_row=last_cat_row)
    cats = Reference(ws_cat, min_col=1, min_row=4, max_row=last_cat_row)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.height, chart.width = 8, 14
    ws_cat.add_chart(chart, "G3")

    # ---------------- Monthly sheet ----------------
    ws_m = wb.create_sheet("Monthly")
    ws_m["A1"] = "Revenue by month"
    ws_m["A1"].font = TITLE_FONT
    ws_m.append([])
    ws_m.append(["month", "orders", "revenue", "net_revenue"])
    style_header(ws_m, 3, 4)
    for row in monthly.itertuples(index=False):
        ws_m.append([row.month, int(row.orders), float(row.revenue), float(row.net_revenue)])
    last_m_row = ws_m.max_row
    for r in range(4, last_m_row + 1):
        ws_m.cell(row=r, column=3).number_format = MONEY_FMT
        ws_m.cell(row=r, column=4).number_format = MONEY_FMT
    autosize(ws_m, {"A": 10, "B": 9, "C": 14, "D": 14})

    line = LineChart()
    line.title = "Net revenue by month"
    line.y_axis.title = "Net revenue (EGP)"
    line.x_axis.title = "Month"
    data = Reference(ws_m, min_col=4, min_row=3, max_row=last_m_row)
    cats = Reference(ws_m, min_col=1, min_row=4, max_row=last_m_row)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    line.height, line.width = 8, 16
    ws_m.add_chart(line, "F3")

    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)

    # Readable KPIs without opening Excel
    total_orders = len(df)
    gross = df["revenue"].sum()
    net = df["net_revenue"].sum()
    summary = {
        "rows": total_orders,
        "gross_revenue": round(float(gross), 2),
        "net_revenue": round(float(net), 2),
        "aov": round(float(df["revenue"].mean()), 2),
        "return_rate": round(float(df["returned"].mean()), 4),
        "top_category": str(by_cat.iloc[0]["category"]),
        "top_category_revenue": float(by_cat.iloc[0]["revenue"]),
        "top_month": str(monthly.sort_values("net_revenue", ascending=False).iloc[0]["month"]),
    }
    summary_txt.parent.mkdir(parents=True, exist_ok=True)
    summary_txt.write_text(
        "\n".join(
            [
                "Monthly Sales Report — computed KPIs (same numbers as the Excel formulas)",
                f"rows: {summary['rows']}",
                f"gross_revenue: {summary['gross_revenue']:,.2f} EGP",
                f"net_revenue: {summary['net_revenue']:,.2f} EGP",
                f"average_order_value: {summary['aov']:,.2f} EGP",
                f"return_rate: {summary['return_rate']:.1%}",
                f"top_category: {summary['top_category']} ({summary['top_category_revenue']:,.2f} EGP)",
                f"top_month_by_net_revenue: {summary['top_month']}",
                "",
                "Category table:",
                by_cat.to_string(index=False),
                "",
                "Monthly table:",
                monthly.to_string(index=False),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return summary


def verify(out: Path) -> dict:
    wb = load_workbook(out)
    summary = wb["Summary"]
    return {
        "sheets": wb.sheetnames,
        "summary_formulas": [summary.cell(row=r, column=2).value for r in range(5, 13)],
        "charts": {"ByCategory": len(wb["ByCategory"]._charts), "Monthly": len(wb["Monthly"]._charts)},
        "sales_rows": wb["Sales"].max_row - 1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the Excel monthly sales report.")
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "sales_2025.csv")
    parser.add_argument("--out", type=Path, default=ROOT / "reports" / "monthly_report.xlsx")
    parser.add_argument("--summary", type=Path, default=ROOT / "reports" / "summary.txt")
    args = parser.parse_args()

    if not args.data.exists():
        raise SystemExit(f"data file not found: {args.data}. Run `python make_data.py` first.")
    summary = build(args.data, args.out, args.summary)
    checks = verify(args.out)
    print("build summary:")
    for key, value in summary.items():
        print(f"  {key}: {value}")
    print(f"wrote {args.out} ({args.out.stat().st_size:,} bytes)")
    print(f"wrote {args.summary}")
    print("verification:")
    print(f"  sheets: {checks['sheets']}")
    print(f"  sales rows: {checks['sales_rows']}")
    print(f"  charts: {checks['charts']}")
    print(f"  first formula: {checks['summary_formulas'][0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
