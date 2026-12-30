"""Generate a deterministic synthetic retail sales dataset (seed = 42).

The shipped sample is synthetic so the project runs offline and reproduces
exactly. Replace data/orders.csv with a real dataset (e.g. UCI Online Retail II)
before publishing the analysis.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_ORDERS = 2600
N_CUSTOMERS = 1200

CATEGORIES = {
    # category: (min price, max price, return probability)
    "Electronics": (900, 9000, 0.11),
    "Home": (250, 2200, 0.06),
    "Fashion": (150, 1400, 0.14),
    "Beauty": (80, 700, 0.04),
    "Sports": (200, 3000, 0.08),
}
REGIONS = ["Cairo", "Alexandria", "Giza", "Delta", "Upper Egypt"]
REGION_P = [0.36, 0.18, 0.16, 0.18, 0.12]
CHANNELS = ["Web", "App", "Store"]
CHANNEL_P = [0.45, 0.40, 0.15]


def build() -> pd.DataFrame:
    rng = np.random.default_rng(SEED)

    months = pd.period_range("2024-01", "2025-12", freq="M")
    # mild upward trend + November/December seasonality
    month_weight = np.array(
        [1 + 0.012 * i + (0.35 if m.month in (11, 12) else 0.0) for i, m in enumerate(months)]
    )
    month_weight = month_weight / month_weight.sum()

    order_months = rng.choice(months, size=N_ORDERS, p=month_weight)
    day_offset = rng.integers(0, 28, size=N_ORDERS)
    order_dates = [
        pd.Timestamp(m.year, m.month, 1) + pd.Timedelta(days=int(d))
        for m, d in zip(order_months, day_offset)
    ]

    cats = rng.choice(list(CATEGORIES), size=N_ORDERS)
    low = np.array([CATEGORIES[c][0] for c in cats])
    high = np.array([CATEGORIES[c][1] for c in cats])
    unit_price = np.round(rng.uniform(low, high), 2)
    quantity = rng.integers(1, 5, size=N_ORDERS)
    discount_pct = rng.choice([0, 5, 10, 20], size=N_ORDERS, p=[0.55, 0.2, 0.15, 0.10])

    return_rates = np.array([CATEGORIES[c][2] for c in cats])
    returned = rng.random(N_ORDERS) < return_rates

    df = pd.DataFrame(
        {
            "order_id": [f"ORD-{100000 + i}" for i in range(1, N_ORDERS + 1)],
            "order_date": [d.strftime("%Y-%m-%d") for d in order_dates],
            "customer_id": [f"CUST-{c:04d}" for c in rng.integers(1, N_CUSTOMERS + 1, size=N_ORDERS)],
            "region": rng.choice(REGIONS, size=N_ORDERS, p=REGION_P),
            "channel": rng.choice(CHANNELS, size=N_ORDERS, p=CHANNEL_P),
            "category": cats,
            "quantity": quantity,
            "unit_price": unit_price,
            "discount_pct": discount_pct,
            "returned": returned.astype(int),
        }
    )
    df["gross_revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100)).round(2)
    df = df.sort_values("order_date").reset_index(drop=True)
    return df


def main() -> None:
    out = Path(__file__).resolve().parents[1] / "data" / "orders.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df = build()
    df.to_csv(out, index=False)
    print(f"wrote {out} ({len(df)} rows, {len(df.columns)} columns)")


if __name__ == "__main__":
    main()
