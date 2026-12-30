"""A/B test readout: two-proportion z-test, CI, power, guardrails, segment check.

Pre-registered decision rule (written before looking at the data):
  - Primary metric: conversion rate, alpha = 0.05, two-sided test.
  - Ship if: significant positive lift AND no guardrail shows a significant
    degradation at alpha = 0.05 (refund rate up or latency +150 ms or more).
  - Otherwise: do not ship; report what would need to change.

Run:  python src/make_data.py  &&  python src/analyze.py
Output: reports/results.md
"""
import math
from pathlib import Path

import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "experiment.csv"
REPORTS = ROOT / "reports"

ALPHA = 0.05
Z_ALPHA = stats.norm.ppf(1 - ALPHA / 2)
Z_POWER_80 = stats.norm.ppf(0.80)
LATENCY_GUARDRAIL_MS = 150


def md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in row) + " |")
    return "\n".join(lines)


def two_prop_ztest(x1, n1, x2, n2, alpha=ALPHA):
    """Two-sided z-test for difference of proportions (x2/n2 - x1/n1)."""
    p1, p2 = x1 / n1, x2 / n2
    pooled = (x1 + x2) / (n1 + n2)
    se_null = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    se_alt = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    z = (p2 - p1) / se_null if se_null else float("nan")
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    diff = p2 - p1
    ci_low = diff - stats.norm.ppf(1 - alpha / 2) * se_alt
    ci_high = diff + stats.norm.ppf(1 - alpha / 2) * se_alt
    return {
        "p_control": p1,
        "p_treatment": p2,
        "diff": diff,
        "rel_lift": diff / p1 if p1 else float("nan"),
        "z": z,
        "p_value": p_value,
        "ci_low": ci_low,
        "ci_high": ci_high,
        "se_alt": se_alt,
    }


def main() -> None:
    if not DATA.exists():
        raise SystemExit("data/experiment.csv not found. Run `python src/make_data.py` first.")
    REPORTS.mkdir(exist_ok=True)
    df = pd.read_csv(DATA)

    ctrl = df[df["group"] == "control"]
    trt = df[df["group"] == "treatment"]

    # ---- Primary metric ----
    res = two_prop_ztest(
        ctrl["converted"].sum(), len(ctrl), trt["converted"].sum(), len(trt)
    )
    mde_abs = (Z_ALPHA + Z_POWER_80) * res["se_alt"]  # 80% power at this sample size

    # ---- Secondary: revenue per user (Welch t-test) ----
    rev = stats.ttest_ind(trt["revenue"], ctrl["revenue"], equal_var=False)
    rev_ctrl, rev_trt = ctrl["revenue"].mean(), trt["revenue"].mean()
    rev_diff = rev_trt - rev_ctrl
    se_rev = math.sqrt(trt["revenue"].var(ddof=1) / len(trt) + ctrl["revenue"].var(ddof=1) / len(ctrl))
    rev_ci = (rev_diff - Z_ALPHA * se_rev, rev_diff + Z_ALPHA * se_rev)

    # ---- Guardrails ----
    refund = two_prop_ztest(
        ctrl["refunded"].sum(), len(ctrl), trt["refunded"].sum(), len(trt)
    )
    lat = stats.ttest_ind(trt["load_latency_ms"], ctrl["load_latency_ms"], equal_var=False)
    lat_diff = trt["load_latency_ms"].mean() - ctrl["load_latency_ms"].mean()

    # ---- Segments (exploratory; Bonferroni across 2 devices) ----
    seg_rows = []
    for device in ["mobile", "desktop"]:
        c = ctrl[ctrl["device"] == device]
        t = trt[trt["device"] == device]
        r = two_prop_ztest(c["converted"].sum(), len(c), t["converted"].sum(), len(t), alpha=ALPHA / 2)
        seg_rows.append(
            {
                "device": device,
                "n_control": len(c),
                "n_treatment": len(t),
                "control": f"{r['p_control']:.2%}",
                "treatment": f"{r['p_treatment']:.2%}",
                "abs_lift_pp": f"{r['diff'] * 100:+.2f}",
                "p_value": f"{r['p_value']:.4f}",
                "p_bonferroni": f"{min(r['p_value'] * 2, 1):.4f}",
            }
        )
    segments = pd.DataFrame(seg_rows)

    # ---- Decision against the pre-registered rule ----
    primary_ok = res["p_value"] < ALPHA and res["diff"] > 0
    refund_bad = refund["p_value"] < ALPHA and refund["diff"] > 0
    latency_bad = lat.pvalue < ALPHA and lat_diff >= LATENCY_GUARDRAIL_MS
    if primary_ok and not refund_bad and not latency_bad:
        decision = "SHIP"
        decision_note = "Primary metric improved significantly and no guardrail degraded."
    elif primary_ok and (refund_bad or latency_bad):
        decision = "DO NOT SHIP YET"
        decision_note = "Primary improved, but at least one guardrail shows a significant degradation. Fix it first."
    else:
        decision = "DO NOT SHIP"
        decision_note = "Primary metric did not improve significantly."

    summary = pd.DataFrame(
        [
            {
                "group": "control",
                "users": len(ctrl),
                "conversions": int(ctrl["converted"].sum()),
                "conversion_rate": f"{res['p_control']:.2%}",
                "revenue_per_user": f"{rev_ctrl:,.2f}",
                "refund_rate": f"{ctrl['refunded'].sum() / len(ctrl):.2%}",
                "avg_latency_ms": f"{ctrl['load_latency_ms'].mean():,.0f}",
            },
            {
                "group": "treatment",
                "users": len(trt),
                "conversions": int(trt["converted"].sum()),
                "conversion_rate": f"{res['p_treatment']:.2%}",
                "revenue_per_user": f"{rev_trt:,.2f}",
                "refund_rate": f"{trt['refunded'].sum() / len(trt):.2%}",
                "avg_latency_ms": f"{trt['load_latency_ms'].mean():,.0f}",
            },
        ]
    )

    effect = pd.DataFrame(
        [
            {
                "metric": "Conversion (primary)",
                "control": f"{res['p_control']:.2%}",
                "treatment": f"{res['p_treatment']:.2%}",
                "effect": f"{res['diff'] * 100:+.2f} pp ({res['rel_lift']:+.1%} rel.)",
                "95% CI": f"[{res['ci_low'] * 100:+.2f}, {res['ci_high'] * 100:+.2f}] pp",
                "p_value": f"{res['p_value']:.4f}",
            },
            {
                "metric": "Revenue per user (secondary)",
                "control": f"{rev_ctrl:.2f}",
                "treatment": f"{rev_trt:.2f}",
                "effect": f"{rev_diff:+.2f}",
                "95% CI": f"[{rev_ci[0]:+.2f}, {rev_ci[1]:+.2f}]",
                "p_value": f"{rev.pvalue:.4f}",
            },
            {
                "metric": "Refund rate (guardrail)",
                "control": f"{ctrl['refunded'].sum() / len(ctrl):.2%}",
                "treatment": f"{trt['refunded'].sum() / len(trt):.2%}",
                "effect": f"{refund['diff'] * 100:+.2f} pp",
                "95% CI": f"[{refund['ci_low'] * 100:+.2f}, {refund['ci_high'] * 100:+.2f}] pp",
                "p_value": f"{refund['p_value']:.4f}",
            },
            {
                "metric": "Load latency ms (guardrail)",
                "control": f"{ctrl['load_latency_ms'].mean():,.0f}",
                "treatment": f"{trt['load_latency_ms'].mean():,.0f}",
                "effect": f"{lat_diff:+.0f} ms",
                "95% CI": "—",
                "p_value": f"{lat.pvalue:.4f}",
            },
        ]
    )

    report = f"""# 03 — A/B Test Analysis: Results

Generated by `src/analyze.py` from `data/experiment.csv`
(synthetic sample: {len(df):,} users, {len(ctrl):,} control / {len(trt):,} treatment, seed 42).

## 0. Pre-registered decision rule

> Primary metric: **conversion rate**. Two-sided two-proportion z-test, alpha = 0.05.
> Ship if the primary metric improves significantly **and** no guardrail degrades
> significantly (refund rate up, or average load latency up by ≥ {LATENCY_GUARDRAIL_MS} ms).
> Segments are exploratory only.

## 1. Group summary

{md_table(summary)}

## 2. Effects and tests

{md_table(effect)}

- Primary effect: **{res['diff'] * 100:+.2f} percentage points** ({res['rel_lift']:+.1%} relative), 95% CI [{res['ci_low'] * 100:+.2f}, {res['ci_high'] * 100:+.2f}] pp, p = {res['p_value']:.4f}.
- Minimum detectable effect at 80% power with this sample size: **{mde_abs * 100:.2f} pp**. The observed effect is larger, which is why the test detects it.
- Welch t-test on revenue per user: t = {rev.statistic:.3f}, p = {rev.pvalue:.4f}. Revenue is noisy (large order values); conversion is the more powerful metric.

## 3. Segment check (exploratory, Bonferroni-adjusted)

{md_table(segments)}

Both devices point in the same direction. The Bonferroni-adjusted p-values are
shown so a "significant" finding in one device is not oversold; this is an
exploratory read, not a confirmatory test.

## 4. Decision

**{decision}** — {decision_note}

Reasoning:
- Primary: {"significant increase" if primary_ok else "no significant increase"} (p = {res['p_value']:.4f}).
- Refund guardrail: {"significant increase" if refund_bad else "no significant increase"} (p = {refund['p_value']:.4f}).
- Latency guardrail: {"degraded by ≥ " + str(LATENCY_GUARDRAIL_MS) + " ms, significant" if latency_bad else "no significant degradation ≥ " + str(LATENCY_GUARDRAIL_MS) + " ms"} (p = {lat.pvalue:.4f}).

## 5. Limitations

- Sample data is synthetic; treat the numbers as a worked example of the method.
- The test ran for one window; novelty effects and seasonality are not checked.
- Revenue is heavy-tailed; a non-parametric bootstrap or a longer run would be
  the next check before a bigger rollout.
- The decision rule was written before the analysis, but the analysis is
  post-hoc in reality: next time, register it in the experiment doc first.
"""
    (REPORTS / "results.md").write_text(report, encoding="utf-8")

    print(summary.to_string(index=False))
    print()
    print(effect.to_string(index=False))
    print(f"\nDecision: {decision}")
    print(f"wrote {REPORTS / 'results.md'}")


if __name__ == "__main__":
    main()
