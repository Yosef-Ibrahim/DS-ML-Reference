# 05 — Credit Card Fraud Detection

| | |
|---|---|
| **Task** | Binary classification with extreme imbalance |
| **Target** | `Class` (1 = fraud) — 0.172% positive |
| **Metric** | **AUPRC (average precision)** primary, ROC-AUC secondary |
| **Difficulty** | ⭐⭐⭐ |
| **Time** | 4–5 days |
| **Stage** | [ML §5](../../Learning%20Resources/README.md) · [Statistics §1](../../Learning%20Resources/README.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟩 Data Science (●) · 🟨 data-engineering (●) · 🟦 Data Analysis (○) · 🟥 ML Engineering (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟨 **Data engineer** | ingestion, duplicate/chronology audit, the **time-based split** that makes the score honest | `src/data.py`, split rule documented in the README |
| 🟩 **Data scientist** | PR-AUC-first model comparison, resampling experiments inside folds | one table: model × resampling × AUPRC × recall@budget |
| 🟦 **Data analyst** | fraud rate over the 48 hours, amount distribution, the alert-budget calculation | `reports/figures/pr_curve.png`, alert cost sheet |
| 🟥 **ML engineer** (light) | threshold packaged as configuration, not a magic number | `config.yaml` with `threshold`, `expected_alerts_per_day` |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Precision/recall, PR curves, why accuracy fails | [§5](../../Learning%20Resources/README.md) · [§1 applied statistics](../../Learning%20Resources/README.md) | 0.172% positives: every default metric lies to you |
| Train/test splitting *by time*, not at random | [§4 → Data engineering tooling](../../Learning%20Resources/README.md) | random splits leak the future into the past here |
| Resampling inside cross-validation folds | [§4 → Feature engineering](../../Learning%20Resources/README.md) | SMOTE before splitting inflates AUPRC to 0.99 and means nothing |
| Cost-sensitive thinking (expected value) | [§1 applied statistics](../../Learning%20Resources/README.md) | the deliverable is dollars saved per day, not an F1 score |
| Pandas on a 151 MB CSV, dtypes, memory | [`Pandas_Reference.md`](../../Libraries/Pandas/Pandas_Reference.md) | 284,807 × 31 will exhaust a naive load on a small laptop |

---

## 1. Problem

Detect fraudulent card transactions among 284,807 anonymised European transactions from two days in September 2013.

492 frauds out of 284,807 is a 1:578 ratio. Every instinct you built on Titanic and Telco breaks here:
- **Accuracy is worthless.** Predicting "legitimate" for everything scores 99.83% — and catches zero fraud.
- **AUC-ROC flatters you.** With 284k negatives, the false-positive rate barely moves even when you flag thousands of good transactions.
- **The operating point is the product.** A fraud team can review ~500 cases a day; precision at that volume is what matters.

**Deliverable:** a model reported with AUPRC, precision/recall at an explicit review budget, and a cost analysis in dollars.

---

## 2. Dataset

| | |
|---|---|
| **Source** | [kaggle.com/datasets/mlg-ulb/creditcardfraud](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) |
| **Size** | 284,807 transactions × 31 columns; `creditcard.csv` ≈ 151 MB |
| **Frauds** | 492 (0.172%); 284,315 legitimate |
| **Features** | `Time` (seconds since first transaction), `V1`–`V28` (**PCA components** — anonymous), `Amount`, `Class` |
| **Time span** | 2 days; frauds are not uniformly distributed across the 48 hours |
| **Access** | Kaggle download (requires account), or `kaggle datasets download -d mlg-ulb/creditcardfraud` |
| **Licence** | Open Database Licence (ULB Machine Learning Group) |

Local: keep the 151 MB CSV **out of git** (`data/` in `.gitignore`, add `data/README.md` with the download command).

---

## 3. A → Z Roadmap

### Phase 0 — Metric decision (30 min)
Write this down before modelling: primary = AUPRC; secondary = recall at a review budget of 0.1% of transactions (~285 alerts/day for 2 days of data). State why ROC-AUC alone is insufficient.

### Phase 1 — EDA with imbalance in mind (2 h)
- `Class.value_counts()` and the 578:1 ratio.
- `Amount` distributions for fraud vs legit (fraud clusters at small amounts, but there are large ones — plot `log1p(Amount)`).
- `Time`: plot frauds over the 48 hours → the day/night pattern matters.
- Correlation with the target for `V1`–`V28` — note that a linear model can already work because PCA components are decorrelated.
- Check for duplicate rows (`df.duplicated().sum()`).

**Output:** `notebooks/01_eda.ipynb`.

### Phase 2 — Splitting (critical, 1 h)
- Prefer **time-based** splitting: train on hour 0–24, test on 24–48. It mimics deployment and is far more honest than a random split.
- If you use a random split, do **stratified** 5-fold and say so in the report — and expect slightly optimistic numbers.
- Never resample the test set.

### Phase 3 — Features (2 h)
- `Hour = (Time // 3600) % 24` (captures the day/night fraud pattern); drop raw `Time`.
- `log_Amount = np.log1p(Amount)`.
- Keep `V1`–`V28` as-is — they are already scaled PCA components.
- Optional: rolling counts of transactions per hour (only if you are careful not to leak forward in time).

### Phase 4 — Baselines (2 h)
| Model | Why |
|---|---|
| `DummyClassifier(most_frequent)` | 99.83% accuracy, 0.5 AUPRC floor — the sanity check |
| Logistic Regression (no resampling) | often surprisingly strong here (~0.72 AUPRC) |
| Logistic Regression + `class_weight="balanced"` | baseline with reweighting |

### Phase 5 — Models (1.5 days)
- Random Forest (`class_weight="balanced_subsample"`).
- XGBoost / LightGBM with `scale_pos_weight ≈ 578` (and without it, to see the difference).
- Isolation Forest / autoencoder as **unsupervised** anomaly baselines (trained on legit-only data) — a genuinely different approach worth comparing.
- Resampling experiments, all **inside** CV: none / undersample / SMOTE / SMOTE+Tomek.

**Output:** one table: model × resampling × AUPRC × ROC-AUC × recall@budget.

### Phase 6 — Threshold selection (half day)
- Sweep thresholds; plot precision, recall, alerts-per-day.
- Pick the threshold where **alerts/day ≈ your review capacity**.
- Report the cost: `missed_fraud × avg_fraud_amount + alerts × review_cost`.

### Phase 7 — Evaluation (half day)
- PR curve (the headline figure), ROC curve for comparison.
- Confusion matrix at the chosen threshold, with counts *and* rates.
- Error analysis: which frauds are missed (patterns in `Amount`/`Hour`)? Which legit transactions are flagged (recurring small amounts?).
- Feature importance / SHAP on the tree model.

### Phase 8 — Report (half day)
`reports/results.md`: AUPRC, recall@budget, cost saved, and a paragraph explaining *why* accuracy was excluded.

---

## 4. Evaluation protocol

- **Primary:** AUPRC (average precision). **Secondary:** recall at a fixed alert budget, precision at that recall, ROC-AUC.
- **Split:** time-based (hours 0–24 → 24–48) preferred; stratified random otherwise. Test set never resampled.
- **Leakage traps:** SMOTE/undersampling before splitting (inflates AUPRC massively); shuffling time-series rows; using `Time` as a raw feature; tuning on the test set's PR curve.
- **Report:** AUPRC is ~0.5 for a random classifier *only* when the positive rate is 50% — here a random score gives AUPRC ≈ 0.0017 (the fraud rate). Say which baseline you compare against.

---

## 5. Reference results — what other people got

| Approach | Metrics | Notes | Source |
|---|---|---|---|
| Logistic Regression / Random Forest / XGBoost | ROC-AUC **0.780 / 0.788 / 0.899** | ULB handbook's own baselines (undersampled setup) | [ULB Fraud Detection Handbook](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_4_PerformanceMetrics/Assessment_RealWorldData.html) |
| LR / RF / XGBoost with SMOTE | ROC-AUC **0.971 / 0.978 / 0.983**; AUPRC **0.724 / 0.871 / 0.867** | the numbers most tutorials quote | [IIETA study](https://iieta.org/journals/ijsse/paper/10.18280/ijsse.150504) |
| Autoencoder + LightGBM (AEELG), SMOTE | AUC **0.9683**, F-measure **0.8027**, recall **93.72%** | hybrid anomaly + supervised | [PeerJ paper](https://peerj.com/articles/cs-2323/) |
| Standalone autoencoder (threshold = 2) | precision **56.50%**, recall **30.55%**, F1 **39.65%** | honest unsupervised baseline | [PeerJ, Table 4](https://peerj.com/articles/cs-2323/) |
| "Everything is legitimate" | accuracy **99.83%**, recall **0** | the trap | [Kaggle dataset page](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) |

---

## 6. Where you should land

| Band | AUPRC | Model |
|---|---|---|
| Random | ~0.002 | no skill |
| Naive | 0.60–0.72 | logistic regression, no reweighting |
| Good | 0.80–0.85 | RF/XGB with `scale_pos_weight` |
| Strong | 0.86–0.88 | tuned XGB/LightGBM, good features |
| Competitive | 0.88–0.90 | ensemble + calibrated threshold + time split |

If you see AUPRC 0.99, you resampled before splitting. If you see accuracy quoted as a headline, walk away.

---

## 7. Deliverables

- [ ] Metric justification written *before* modelling
- [ ] Time-based split (or documented reason for random)
- [ ] Comparison table: model × resampling × AUPRC/ROC-AUC/recall@budget
- [ ] PR curve as the headline figure
- [ ] Threshold chosen from an explicit review capacity
- [ ] Cost analysis in dollars per day
- [ ] Unsupervised baseline (autoencoder or Isolation Forest) for contrast

## 8. Common mistakes

1. SMOTE the whole dataset, then split → AUPRC jumps to 0.99 and means nothing.
2. Headline accuracy of 99.8%.
3. Judging models by ROC-AUC only — it hides the precision collapse at realistic thresholds.
4. Threshold fixed at 0.5 while the class prior is 0.0017.
5. Committing the 151 MB CSV to git.
6. Using `V1`–`V28` as if they were interpretable (they are anonymised PCA components — say so in the report).
