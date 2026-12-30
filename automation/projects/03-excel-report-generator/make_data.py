"""Generate deterministic sample CSVs for the Excel report project (seed = 42)."""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N = 900
CATEGORIES = ["Electronics", "Home", "Fashion", "Beauty", "Sports"]
REGIONS = ["Cairo", "Alexandria", "Giza", "Delta", "Upper Egypt"]
REGION_P = [0.36, 0.18, 0.16, 0.18, 0.12]


def main() -> None:
    rng = np.random.default_rng(SEED)
    months = pd.period_range("2025-01", "2025-12", freq="M")
    month_w = np.array([1 + 0.02 * i + (0.30 if m.month in (11, 12) else 0) for i, m in enumerate(months)])
    month_w /= month_w.sum()

    chosen = rng.choice(months, size=N, p=month_w)
    dates = [pd.Timestamp(m.year, m.month, 1) + pd.Timedelta(days=int(rng.integers(0, 28))) for m in chosen]
    cats = rng.choice(CATEGORIES, size=N)
    price = np.round(rng.uniform(100, 4000, size=N), 2)
    qty = rng.integers(1, 5, size=N)
    disc = rng.choice([0, 5, 10, 20], size=N, p=[0.55, 0.2, 0.15, 0.1])
    revenue = (price * qty * (1 - disc / 100)).round(2)
    returned = (rng.random(N) < 0.08).astype(int)

    df = pd.DataFrame(
        {
            "order_id": [f"ORD-{700000 + i}" for i in range(1, N + 1)],
            "order_date": [d.strftime("%Y-%m-%d") for d in dates],
            "region": rng.choice(REGIONS, size=N, p=REGION_P),
            "category": cats,
            "quantity": qty,
            "unit_price": price,
            "discount_pct": disc,
            "revenue": revenue,
            "returned": returned,
        }
    ).sort_values("order_date")

    out = Path(__file__).resolve().parent / "data" / "sales_2025.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"wrote {out} ({len(df)} rows)")


if __name__ == "__main__":
    main()
