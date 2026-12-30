"""Invariant tests for the cleaning rules in src/audit.py."""
import re
import sys
from pathlib import Path

import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))

from audit import EMAIL_RE, MAX_DATE, clean  # noqa: E402

CLEAN_CSV = PROJECT / "reports" / "clean_orders.csv"


def _clean_df():
    raw = pd.read_csv(PROJECT / "data" / "orders_raw.csv", dtype={"order_date": str, "quantity": object})
    df, _ = clean(raw)
    return df


def test_no_duplicates():
    df = _clean_df()
    assert not df.duplicated().any()
    assert not df["order_id"].duplicated().any()


def test_dates_iso_and_not_future():
    df = _clean_df()
    assert df["order_date"].str.match(r"^\d{4}-\d{2}-\d{2}$").all()
    assert (pd.to_datetime(df["order_date"]) <= MAX_DATE).all()


def test_price_and_quantity_valid():
    df = _clean_df()
    assert (df["unit_price"] > 0).all()
    assert df["quantity"].map(lambda v: float(v).is_integer()).all()
    assert (df["quantity"].astype(int) > 0).all()


def test_emails_and_flag_consistent():
    df = _clean_df()
    valid = df["is_valid_email"]
    assert df.loc[valid, "customer_email"].str.match(EMAIL_RE).all()
    assert df.loc[~valid, "customer_email"].isna().all()


def test_country_vocabulary():
    df = _clean_df()
    assert set(df["country"]) <= {"Egypt", "KSA", "UAE"}


def test_age_range_or_missing():
    df = _clean_df()
    ages = df["customer_age"].dropna()
    assert ages.between(13, 100).all()


def test_report_csv_matches_clean_run():
    if CLEAN_CSV.exists():
        shipped = pd.read_csv(CLEAN_CSV)
        fresh = _clean_df()
        assert len(shipped) == len(fresh)
