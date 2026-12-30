"""Generate a deliberately messy orders dataset (seed = 42).

Injected defects (each row tagged only implicitly so the audit has to find them):
  - 40 exact duplicate rows
  - 25 conflicting duplicate order_id (same id, different amount)
  - 60 emails with whitespace / uppercase
  - 30 invalid emails
  - 45 dates in DD/MM/YYYY format instead of ISO
  - 15 impossible dates ("31/02/2024", "unknown")
  - 12 future dates (2027)
  - 20 rows with zero or negative unit_price
  - 35 rows with missing quantity
  - 18 rows with non-numeric quantity ("two")
  - 25 rows with out-of-range age (150, -3) and 20 missing ages
  - 30 country variants ("egypt", "EGYPT ", "EG", "Egypt ")
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_CLEAN = 1500

COUNTRIES = ["Egypt", "KSA", "UAE"]
CATEGORIES = ["Electronics", "Home", "Fashion", "Beauty", "Sports"]


def idx(rng, used, n):
    """Pick n distinct indices not already used."""
    out = []
    while len(out) < n:
        i = int(rng.integers(0, N_CLEAN))
        if i not in used and i not in out:
            out.append(i)
    used.update(out)
    return out


def main() -> None:
    rng = np.random.default_rng(SEED)
    n = N_CLEAN

    df = pd.DataFrame(
        {
            "order_id": [f"ORD-{500000 + i}" for i in range(1, n + 1)],
            "order_date": pd.date_range("2024-01-01", periods=n, freq="8h").strftime("%Y-%m-%d"),
            "customer_email": [f"customer{i}@example.com" for i in range(1, n + 1)],
            "customer_age": rng.integers(18, 70, size=n),
            "country": rng.choice(COUNTRIES, size=n, p=[0.6, 0.25, 0.15]),
            "category": rng.choice(CATEGORIES, size=n),
            "quantity": rng.integers(1, 5, size=n),
            "unit_price": np.round(rng.uniform(50, 5000, size=n), 2),
        }
    )

    used: set[int] = set()

    # email issues
    for i in idx(rng, used, 60):
        df.loc[i, "customer_email"] = "  " + df.loc[i, "customer_email"].upper() + " "
    for i, bad in zip(idx(rng, used, 30), ["not-an-email", "a@b", "user-at-example.com", "user@", "@example.com", "space in@mail.com"] * 5):
        df.loc[i, "customer_email"] = bad

    # date format issues
    for i in idx(rng, used, 45):
        d = pd.Timestamp(df.loc[i, "order_date"])
        df.loc[i, "order_date"] = d.strftime("%d/%m/%Y")
    for i, bad in zip(idx(rng, used, 15), ["31/02/2024", "unknown", "2024-13-01", "00/00/0000", ""] * 3):
        df.loc[i, "order_date"] = bad
    for i in idx(rng, used, 12):
        df.loc[i, "order_date"] = "2027-06-15"

    # price issues
    for i in idx(rng, used, 20):
        df.loc[i, "unit_price"] = float(rng.choice([0.0, -15.0, -120.5]))
    # quantity issues (object dtype needed after this)
    for i in idx(rng, used, 35):
        df.loc[i, "quantity"] = np.nan
    df["quantity"] = df["quantity"].astype(object)
    for i in idx(rng, used, 18):
        df.loc[i, "quantity"] = "two"

    # age issues
    for i, bad in zip(idx(rng, used, 25), [150, -3, 121, 0, 999] * 5):
        df.loc[i, "customer_age"] = bad
    for i in idx(rng, used, 20):
        df.loc[i, "customer_age"] = np.nan

    # country variants
    variants = {"egypt": "Egypt", "EGYPT ": "Egypt", "EG": "Egypt", "Egypt ": "Egypt", "ksa": "KSA", "KSA ": "KSA", "uae": "UAE", "UAE ": "UAE"}
    for i, v in zip(idx(rng, used, 30), list(variants) * 4):
        df.loc[i, "country"] = variants[v]
        # force the exact variant text
        df.loc[i, "country"] = v

    # conflicting duplicate order_id: copy rows under a new id with different amount
    for i, new_price in zip(idx(rng, used, 25), rng.uniform(60, 4000, size=25)):
        new_row = df.loc[i].copy()
        new_row["unit_price"] = round(float(new_price), 2)
        df = pd.concat([df, new_row.to_frame().T], ignore_index=True)

    # exact duplicate rows
    dup_source = df.iloc[idx(rng, used, 40)]
    df = pd.concat([df, dup_source], ignore_index=True)

    df = df.sample(frac=1.0, random_state=SEED).reset_index(drop=True)

    out = Path(__file__).resolve().parents[1] / "data" / "orders_raw.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"wrote {out} ({len(df)} rows, {len(df.columns)} columns)")


if __name__ == "__main__":
    main()
