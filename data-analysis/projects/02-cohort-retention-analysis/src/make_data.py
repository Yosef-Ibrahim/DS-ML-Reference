"""Generate deterministic synthetic subscription data (seed = 42).

Outputs:
  data/subscriptions.csv  user_id, signup_date, plan, channel, monthly_price
  data/activity.csv       user_id, month, active

Each user stays active for `tenure` months; tenure depends on plan and channel.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_USERS = 1200
COHORTS = pd.period_range("2024-01", "2024-12", freq="M")
MAX_MONTHS = 12

PLAN_PRICE = {"Basic": 199.0, "Plus": 399.0, "Premium": 699.0}
PLAN_P = [0.50, 0.32, 0.18]
# monthly churn hazard per plan (higher = leaves sooner)
PLAN_HAZARD = {"Basic": 0.085, "Plus": 0.050, "Premium": 0.030}
CHANNEL_HAZARD = {"Organic": 0.0, "Referral": -0.015, "Ads": 0.020}


def main() -> None:
    rng = np.random.default_rng(SEED)
    root = Path(__file__).resolve().parents[1]
    data = root / "data"
    data.mkdir(parents=True, exist_ok=True)

    users = []
    activity = []
    uid = 0
    for cohort in COHORTS:
        cohort_size = N_USERS // len(COHORTS) + rng.integers(-12, 13)
        for _ in range(cohort_size):
            uid += 1
            user_id = f"U{uid:05d}"
            plan = rng.choice(list(PLAN_PRICE), p=PLAN_P)
            channel = rng.choice(["Organic", "Referral", "Ads"], p=[0.45, 0.20, 0.35])
            hazard = PLAN_HAZARD[plan] + CHANNEL_HAZARD[channel]
            # geometric tenure: number of active months including the signup month
            tenure = 1 + int(rng.geometric(max(min(hazard, 0.5), 0.02))) - 1
            tenure = max(1, min(tenure, MAX_MONTHS))

            signup_day = int(rng.integers(1, 28))
            users.append(
                {
                    "user_id": user_id,
                    "signup_date": f"{cohort.year:04d}-{cohort.month:02d}-{signup_day:02d}",
                    "plan": plan,
                    "channel": channel,
                    "monthly_price": PLAN_PRICE[plan],
                }
            )
            for idx in range(MAX_MONTHS):
                month = cohort + idx
                if month > pd.Period("2025-12", freq="M"):
                    break
                activity.append(
                    {
                        "user_id": user_id,
                        "month": f"{month.year:04d}-{month.month:02d}",
                        "active": 1 if idx < tenure else 0,
                    }
                )

    subs = pd.DataFrame(users)
    act = pd.DataFrame(activity)
    subs.to_csv(data / "subscriptions.csv", index=False)
    act.to_csv(data / "activity.csv", index=False)
    print(f"wrote {data / 'subscriptions.csv'} ({len(subs)} users)")
    print(f"wrote {data / 'activity.csv'} ({len(act)} rows)")


if __name__ == "__main__":
    main()
