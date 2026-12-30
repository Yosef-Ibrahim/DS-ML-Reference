"""Generate deterministic synthetic e-commerce funnel events (seed = 42).

Funnel steps: view_home -> view_product -> add_to_cart -> start_checkout -> purchase
Segments: device (mobile / desktop), channel (Organic / Paid / Email / Direct), country.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_SESSIONS = 5000
STEPS = ["view_home", "view_product", "add_to_cart", "start_checkout", "purchase"]
COUNTRIES = ["Egypt", "KSA", "UAE"]
COUNTRY_P = [0.60, 0.25, 0.15]


def step_probabilities(device: str, channel: str) -> list[float]:
    """P(reach next step | reached current step) for steps 1..4."""
    p_product = 0.80 if channel != "Email" else 0.84
    p_cart = 0.42 if device == "mobile" else 0.50
    p_checkout = 0.62 if device == "mobile" else 0.70
    p_purchase = 0.55 if channel == "Paid" else 0.68
    return [p_product, p_cart, p_checkout, p_purchase]


def main() -> None:
    rng = np.random.default_rng(SEED)
    devices = rng.choice(["mobile", "desktop"], size=N_SESSIONS, p=[0.64, 0.36])
    channels = rng.choice(["Organic", "Paid", "Email", "Direct"], size=N_SESSIONS, p=[0.35, 0.30, 0.15, 0.20])
    countries = rng.choice(COUNTRIES, size=N_SESSIONS, p=COUNTRY_P)

    base = pd.Timestamp("2025-01-01 08:00:00")
    rows = []
    for i in range(N_SESSIONS):
        session_id = f"S{i + 1:05d}"
        user_id = f"U{rng.integers(1, 3200):05d}"
        ts = base + pd.Timedelta(minutes=int(rng.integers(0, 60 * 24 * 60)))
        probs = step_probabilities(devices[i], channels[i])

        reached = True
        for s_idx, step in enumerate(STEPS):
            if not reached:
                break
            rows.append(
                {
                    "session_id": session_id,
                    "user_id": user_id,
                    "event_time": ts.strftime("%Y-%m-%d %H:%M:%S"),
                    "event": step,
                    "device": devices[i],
                    "channel": channels[i],
                    "country": countries[i],
                }
            )
            if s_idx < len(probs):
                if rng.random() >= probs[s_idx]:
                    reached = False
                else:
                    ts = ts + pd.Timedelta(seconds=int(rng.integers(20, 600)))
                if step == "start_checkout" and reached:
                    # purchase happens 1-5 minutes after checkout start
                    ts = ts + pd.Timedelta(seconds=int(rng.integers(60, 300)))

    out = Path(__file__).resolve().parents[1] / "data" / "events.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows).sort_values(["session_id", "event_time"])
    df.to_csv(out, index=False)
    print(f"wrote {out} ({len(df)} events, {df['session_id'].nunique()} sessions)")


if __name__ == "__main__":
    main()
