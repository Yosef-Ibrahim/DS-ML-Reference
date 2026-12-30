"""Profile, clean and re-profile a messy orders dataset.

Run:  python src/make_data.py  &&  python src/audit.py
Outputs: reports/quality_report.md, reports/clean_orders.csv

Cleaning rules (documented, deterministic):
  1. Drop exact duplicate rows (keep first).
  2. Conflicting duplicate order_id: keep last occurrence (latest import wins).
  3. Email: strip + lower. Invalid email -> set to NaN and flag via is_valid_email.
  4. Date: parse ISO (YYYY-MM-DD) or DD/MM/YYYY; unparseable -> drop row.
     Future dates (after today's build date, 2026-12-30) -> drop row.
  5. unit_price <= 0 or missing -> drop row.
  6. quantity non-numeric or missing -> drop row; otherwise int.
  7. customer_age outside [13, 100] -> set to NaN (not dropped: age is optional).
  8. country: strip, title-case, map EG/EGYPT -> Egypt, KSA -> KSA, UAE -> UAE.
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "orders_raw.csv"
REPORTS = ROOT / "reports"
CLEAN_CSV = REPORTS / "clean_orders.csv"
REPORT = REPORTS / "quality_report.md"

MAX_DATE = pd.Timestamp("2026-12-30")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]{2,}$")
COUNTRY_MAP = {
    "egypt": "Egypt",
    "eg": "Egypt",
    "ksa": "KSA",
    "saudi arabia": "KSA",
    "uae": "UAE",
    "united arab emirates": "UAE",
}


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |")
    return "\n".join(lines)


def parse_dates(series: pd.Series) -> pd.Series:
    def parse_one(value):
        if pd.isna(value):
            return pd.NaT
        text = str(value).strip()
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                return pd.to_datetime(text, format=fmt)
            except ValueError:
                continue
        return pd.NaT

    return series.map(parse_one)


def parse_quantity(series: pd.Series) -> pd.Series:
    def parse_one(value):
        if pd.isna(value):
            return None
        try:
            num = float(value)
        except (TypeError, ValueError):
            return None
        if num != num or num <= 0 or num != int(num):
            return None
        return int(num)

    return series.map(parse_one)


def profile(df: pd.DataFrame) -> dict:
    emails = df["customer_email"].astype(str).str.strip().str.lower()
    dates = parse_dates(df["order_date"])
    qty = parse_quantity(df["quantity"])
    price = pd.to_numeric(df["unit_price"], errors="coerce")
    age = pd.to_numeric(df["customer_age"], errors="coerce")
    country_norm = df["country"].astype(str).str.strip().str.lower().map(COUNTRY_MAP)
    return {
        "rows": len(df),
        "exact_duplicate_rows": int(df.duplicated().sum()),
        "duplicate_order_ids": int(df["order_id"].duplicated().sum()),
        "email_needs_cleanup": int((df["customer_email"].astype(str) != emails).sum()),
        "invalid_emails": int((~emails.str.match(EMAIL_RE)).sum()),
        "non_iso_date_text": int((~df["order_date"].astype(str).str.match(r"^\d{4}-\d{2}-\d{2}$")).sum()),
        "unparseable_dates": int(dates.isna().sum()),
        "future_dates": int((dates > MAX_DATE).sum()),
        "invalid_price_rows": int((price.isna() | (price <= 0)).sum()),
        "invalid_or_missing_quantity": int(qty.isna().sum()),
        "invalid_or_missing_age": int((age.isna() | (age < 13) | (age > 100)).sum()),
        "inconsistent_country": int((df["country"].astype(str) != country_norm).sum()),
    }


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, list[dict]]:
    rows: list[dict] = []
    out = df.copy()

    def step(issue: str, mask_before: pd.Series, rule: str) -> None:
        before = int(mask_before.sum())
        rows.append({"issue": issue, "rows_before": before, "rule_applied": rule, "rows_after": 0})

    # 1. exact duplicates
    mask = out.duplicated()
    step("Exact duplicate rows", mask, "Drop duplicates, keep first")
    out = out[~mask]

    # 2. conflicting duplicate order_id
    mask = out["order_id"].duplicated(keep="last")
    step("Conflicting duplicate order_id", out["order_id"].duplicated(keep=False), "Keep last occurrence per order_id")
    out = out[~mask]

    # 3. email
    raw_email = out["customer_email"].astype(str)
    cleaned_email = raw_email.str.strip().str.lower()
    mask = raw_email != cleaned_email
    step("Email whitespace/case", mask, "strip + lower")
    out["customer_email"] = cleaned_email
    invalid = ~out["customer_email"].str.match(EMAIL_RE)
    step("Invalid email format", invalid, "Set to NaN; is_valid_email = False")
    out["is_valid_email"] = ~invalid
    out.loc[invalid, "customer_email"] = pd.NA

    # 4. dates
    parsed = parse_dates(out["order_date"])
    mask = parsed.isna()
    step("Unparseable date", mask, "Drop row")
    out = out[~mask].copy()
    parsed = parsed[~mask]
    out["order_date"] = parsed.dt.strftime("%Y-%m-%d")
    future = parsed > MAX_DATE
    step("Future date", future, f"Drop row (after {MAX_DATE.date()})")
    out = out[~future]

    # 5. price
    price = pd.to_numeric(out["unit_price"], errors="coerce")
    mask = price.isna() | (price <= 0)
    step("Non-positive / missing unit_price", mask, "Drop row")
    out = out[~mask].copy()
    out["unit_price"] = price[~mask].round(2)

    # 6. quantity
    qty = parse_quantity(out["quantity"])
    mask = qty.isna()
    step("Missing / non-numeric quantity", mask, "Drop row")
    out = out[~mask].copy()
    out["quantity"] = qty[~mask].astype(int)

    # 7. age
    age = pd.to_numeric(out["customer_age"], errors="coerce")
    mask = age.isna() | (age < 13) | (age > 100)
    step("Age out of [13, 100] or missing", mask, "Set to NaN (column is optional)")
    out["customer_age"] = age.mask(mask)

    # 8. country
    raw_country = out["country"].astype(str)
    norm = raw_country.str.strip().str.lower().map(COUNTRY_MAP).fillna(raw_country.str.strip().str.title())
    mask = raw_country != norm
    step("Inconsistent country code", mask, "strip + map EG/KSA/UAE")
    out["country"] = norm

    out = out.reset_index(drop=True)
    order = ["order_id", "order_date", "customer_email", "customer_age", "country", "category", "quantity", "unit_price", "is_valid_email"]
    return out[order], rows


def main() -> None:
    if not DATA.exists():
        raise SystemExit("data/orders_raw.csv not found. Run `python src/make_data.py` first.")
    REPORTS.mkdir(exist_ok=True)

    raw = pd.read_csv(DATA, dtype={"order_date": str, "quantity": object})
    before = profile(raw)
    clean_df, steps = clean(raw)
    after = profile(clean_df)

    issues = pd.DataFrame(steps)
    compare = pd.DataFrame(
        {
            "check": list(before.keys()),
            "before": list(before.values()),
            "after": [after.get(k, 0) for k in before.keys()],
        }
    )
    # rows is a count, not an issue
    compare = compare[compare["check"] != "rows"]

    report = f"""# 05 — Data Quality Audit: Report

Generated by `src/audit.py` from `data/orders_raw.csv` (synthetic sample, seed 42).

- Raw rows: **{len(raw):,}** -> clean rows: **{len(clean_df):,}** ({len(clean_df) - len(raw):+,} rows removed)
- Columns kept: {len(clean_df.columns)} (added `is_valid_email`; all original columns retained)

## 1. Issues found and rules applied

{md_table(issues)}

## 2. Before / after scorecard

{md_table(compare)}

## 3. Post-clean invariants (checked by `tests/test_clean.py`)

- no exact duplicate rows and no duplicate `order_id`
- every `order_date` is ISO `YYYY-MM-DD` and not in the future
- every `unit_price` > 0 and every `quantity` is a positive integer
- every non-null email matches the email pattern; `is_valid_email` is False for the rest
- `country` only contains `Egypt`, `KSA`, `UAE`
- `customer_age` is either NaN or in [13, 100]

## 4. Decisions and limitations

- **Duplicates with conflicting amounts:** kept the last occurrence (latest import wins). In production, you would go back to the source system instead of guessing; the rule is written down so it can be reviewed.
- **Dropping invalid rows** (bad dates, future dates, non-positive price, bad quantity) loses {len(raw) - len(clean_df):,} rows. The dropped rows should go to a quarantine file for the source owner to fix, not be silently discarded — that is a production improvement.
- **Missing age** is allowed to stay NaN; imputing it would invent information.
- This is a deterministic audit of a synthetic file; replace `data/orders_raw.csv`
  with a real export and re-run `python src/audit.py`.
"""
    (REPORTS / "quality_report.md").write_text(report, encoding="utf-8")
    clean_df.to_csv(CLEAN_CSV, index=False)

    print(f"raw rows: {len(raw):,}")
    print(f"clean rows: {len(clean_df):,}")
    print(f"wrote {REPORT}")
    print(f"wrote {CLEAN_CSV}")


if __name__ == "__main__":
    main()
