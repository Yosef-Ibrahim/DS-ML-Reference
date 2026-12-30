"""Generate deterministic synthetic A/B test data (seed = 42).

Experiment: new checkout flow (treatment) vs current checkout (control).
Primary metric: conversion rate. Guardrails: refund rate, page load time.
Segments: device (mobile / desktop).
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_PER_GROUP = 12000
CONTROL_CONV = 0.1040
TREATMENT_CONV = 0.1185  # +1.45 pp absolute (~+14% relative)
CONTROL_REFUND = 0.030
TREATMENT_REFUND = 0.0315
CONTROL_LATENCY_MS = 1450
TREATMENT_LATENCY_MS = 1490


def main() -> None:
    rng = np.random.default_rng(SEED)
    n = N_PER_GROUP * 2
    group = np.array(["control"] * N_PER_GROUP + ["treatment"] * N_PER_GROUP)
    rng.shuffle(group)

    conv_p = np.where(group == "treatment", TREATMENT_CONV, CONTROL_CONV)
    converted = rng.random(n) < conv_p

    # order value only exists for converters
    order_value = np.round(rng.lognormal(mean=5.6, sigma=0.5, size=n), 2)

    refund_p = np.where(group == "treatment", TREATMENT_REFUND, CONTROL_REFUND)
    refunded = (rng.random(n) < refund_p) & converted

    latency = np.round(
        np.where(group == "treatment", TREATMENT_LATENCY_MS, CONTROL_LATENCY_MS)
        + rng.normal(0, 180, size=n)
    ).clip(200).astype(int)

    device = rng.choice(["mobile", "desktop"], size=n, p=[0.62, 0.38])
    tenure = rng.integers(1, 60, size=n)

    df = pd.DataFrame(
        {
            "user_id": [f"U{i:06d}" for i in range(1, n + 1)],
            "group": group,
            "converted": converted.astype(int),
            "revenue": np.where(converted, order_value, 0.0),
            "refunded": refunded.astype(int),
            "load_latency_ms": latency,
            "device": device,
            "tenure_days": tenure,
        }
    )

    out = Path(__file__).resolve().parents[1] / "data" / "experiment.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"wrote {out} ({len(df)} users, {df['converted'].mean():.2%} conversion)")


if __name__ == "__main__":
    main()
