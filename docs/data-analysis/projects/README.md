# Data Analysis Projects

**Author:** Youssef Ibrahim Mohamed Soliman  
**GitHub:** https://github.com/Yosef-Ibrahim  
**Email:** youssefibrahimelisely@gmail.com  
**Phone:** 01119834356

> **📍 You are here:** Home → 🟦 Data Analysis Track → Projects  
> **🔙 Before you:** [Data Analysis Roadmap](../Data_Analysis_Roadmap.md)  
> **▶️ Next step:** [Project 01 — Retail Sales Analysis](./01-retail-sales-analysis/README.md)

Five complete analyst projects. Each folder has a brief (`README.md`), a seeded
sample-data generator, runnable analysis code, and a `reports/results.md` that
the code writes. Replace the sample data with a real dataset (links in the
[roadmap §4](../Data_Analysis_Roadmap.md#4-real-datasets-for-your-own-projects))
before you publish the work.

## Projects

| # | Project | Question | Skills | Real dataset to swap in |
|---|---|---|---|---|
| 01 | [Retail Sales Analysis](./01-retail-sales-analysis/) | Where is revenue coming from, and why is it moving? | SQL joins/aggregation, KPIs, MoM growth, avoidable return cost | UCI Online Retail II |
| 02 | [Cohort Retention Analysis](./02-cohort-retention-analysis/) | Do newer cohorts stay longer, and what is churn? | Cohort labels, retention matrix, churn, LTV | Telco churn / subscription data |
| 03 | [A/B Test Analysis](./03-ab-test-analysis/) | Did the new checkout flow increase conversion? | Hypothesis, power, z-test, CI, guardrails, decision | Your own experiment export |
| 04 | [Funnel Conversion Analysis](./04-funnel-conversion-analysis/) | Where do users leave the purchase funnel? | Event funnel with CTEs, drop-off, segment comparison | Olist / GA4 event export |
| 05 | [Data Quality Audit](./05-data-quality-audit/) | What is wrong with this data, and how do we fix it? | Profiling, cleaning rules, before/after scorecard, pytest | Any of the above (scuffed copy) |

## Suggested order

1. **01 Retail Sales** — first SQL + pandas project. Do it after modules 01–04.
2. **05 Data Quality Audit** — learn to distrust data before analysing it. Do it after 05–06.
3. **03 A/B Test** — the statistics project. Do it after module 07.
4. **04 Funnel** — SQL event modelling. Do it after module 09.
5. **02 Cohort Retention** — hardest analyst logic; do it after 04 and 09.

## How each project runs

```bash
cd data-analysis/projects/<project>
pip install -r requirements.txt
python src/make_data.py      # writes the seeded sample CSV into data/
python src/analyze.py        # writes reports/results.md and CSV/PNG outputs
```

(or `python src/audit.py` for project 05).

## Quality bar (no leaderboard)

Analyst projects are not scored on an accuracy metric. Each is checked against
the [REVIEW.md](../../REVIEW.md) axes: does the number answer the question, is
the calculation correct, is the data-cleaning defensible, is the recommendation
specific and honest about its limits.

| Level | What it looks like | Score band (REVIEW.md) |
|---|---|---|
| Pass | correct SQL/pandas, numbers match a manual spot-check, findings listed | 60–69 |
| Good | clear metric definitions, quality checks written down, chart per finding, one concrete recommendation | 70–84 |
| Strong | like Good + validates results (tests/asserts), addresses alternative explanations, states limitations, another analyst can re-run in one command | 85+ |

## 📬 Contributing

Have a cleaner dataset, a better question, or a correction? Contact:

- **Youssef Ibrahim Mohamed Soliman**
- 📱 01119834356
- 📧 youssefibrahimelisely@gmail.com
- 💻 https://github.com/Yosef-Ibrahim
