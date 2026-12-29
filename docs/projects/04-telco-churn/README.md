# 04 — Telco Customer Churn

| | |
|---|---|
| **Task** | Imbalanced binary classification, business-facing |
| **Target** | `Churn` (Yes/No) — 26.5% positive |
| **Metric** | ROC-AUC (primary), precision/recall at a chosen threshold |
| **Difficulty** | ⭐⭐ |
| **Time** | 3–4 days |
| **Stage** | [ML §5](../../Learning%20Resources/README.md) · [EDA guide](../../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟦 Data Analysis (●) · 🟩 Data Science (●) · 🟥 ML Engineering (●) · 🟨 data-engineering (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🧑‍💼 **Stakeholder / product** | the cost matrix and the call-centre capacity that sets the threshold | one paragraph + a table of `missed churner` vs `wasted offer` costs |
| 🟦 **Data analyst** | churn rate by contract/tenure/payment, the segment story | `notebooks/01_eda.ipynb`, five plots, three insights |
| 🟩 **Data scientist** | encoding, class weighting, calibration, threshold sweep | CV table (LR/RF/GBM ± SMOTE), calibrated probabilities |
| 🟥 **ML engineer** | a scoring function returning a probability, ready for an endpoint | `predict_churn(df) -> float` + model info block |
| 🟨 **Data engineer** (light) | `TotalCharges` string→numeric policy, one clean load path | `src/data.py::load_and_clean()` |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Descriptive statistics, rate comparison, confidence intervals | [§1 applied statistics](../../Learning%20Resources/README.md) · [`data-science/statistics/`](../../data-science/statistics/README.md) | "26.5% churn" is only meaningful against a segment baseline |
| Classification metrics: precision/recall/ROC/PR, calibration | [§5](../../Learning%20Resources/README.md) | the whole project is a metrics-and-threshold argument |
| Class imbalance handling (weights, SMOTE inside folds) | [§4 → Feature engineering](../../Learning%20Resources/README.md) | 73/27 imbalance is easy to break with one wrong line |
| Pandas joins/apply for segment tables | [`Pandas_Reference.md`](../../Libraries/Pandas/Pandas_Reference.md) | 16 categorical columns need reshaping before modelling |
| SQL for the "which segment churns" questions | [`SQL_Reference.md`](../../data-engineering/03-sql/SQL_Reference.md) | the same analysis is expected in SQL in a real job |

---

## 1. Problem

A telecom company wants to know which customers will cancel their subscription next month, so retention can call them before they leave.

The modelling is easy; the **framing** is the project. You must decide: is a false negative (a churner you missed) or a false positive (a loyal customer you discount for) more expensive? That decision fixes your threshold, and the threshold fixes your reported score — which is why accuracy is the wrong headline metric here.

**Deliverable:** a churn model + a *business* write-up: expected saves per 1,000 customers contacted, the threshold you chose, and why.

---

## 2. Dataset

| | |
|---|---|
| **Source** | [kaggle.com/datasets/blastchar/telco-customer-churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) |
| **Size** | 7,043 customers × 21 columns |
| **Target** | `Churn` — 5,174 stayed (73.46%) / 1,869 churned (26.54%) |
| **Types** | 3 numeric (`tenure`, `MonthlyCharges`, `TotalCharges`), 16 categorical (contract, internet service, payment method, …) |
| **Known trap** | `TotalCharges` is a **string** with 11 blank values (customers with `tenure = 0`) |
| **Access** | Kaggle download, or `kaggle datasets download -d blastchar/telco-customer-churn` |
| **Licence** | Public / educational use (IBM sample dataset) |

---

## 3. A → Z Roadmap

### Phase 0 — Business framing (1 h — do this first, in writing)
- Who acts on the prediction? A retention team with limited call capacity.
- Cost matrix: assume a save is worth ~$500 LTV, a retention offer costs ~$50, a missed churner costs the full LTV.
- That asymmetry says: **maximise recall at an acceptable precision**, and report the threshold.

### Phase 1 — EDA (2 h)
- Churn rate overall and by `Contract`, `InternetService`, `PaymentMethod`, `tenure` band.
- `tenure` distribution: churn concentrates in the first 6 months — plot it.
- `MonthlyCharges` vs churn: higher bills churn more; fibre optic churns most.
- Check `TotalCharges` blanks (they are the 11 `tenure = 0` customers).

**Output:** `notebooks/01_eda.ipynb` with 5 plots and 3 written insights.

### Phase 2 — Cleaning (1 h)
- `TotalCharges` → `pd.to_numeric(errors="coerce")`; the 11 blanks become 0 (they are new customers).
- `customerID` → drop (identifier, no signal).
- `SeniorCitizen` is 0/1 already — keep as binary, don't one-hot.
- Check duplicates on `customerID`.

**Output:** `src/data.py::load_and_clean()`.

### Phase 3 — Features (half day)
- `tenure_band` (0–6, 7–12, 13–24, 25–48, 49+ months).
- `num_services` = count of the 9 add-on service columns that are `"Yes"`.
- `AvgMonthlySpend = TotalCharges / max(tenure, 1)`.
- `IsNewCustomer = tenure <= 3`.
- One-hot all nominal columns **inside** the pipeline (`OneHotEncoder(handle_unknown="ignore")`).
- Optional: `Contract` is ordinal → encode `Month-to-month < One year < Two year`.

### Phase 4 — Baseline (1 h)
- `DummyClassifier(most_frequent)` → **73.46% accuracy, 0.5 ROC-AUC, 0 recall**. Print this. It is the reason accuracy is banned here.
- Logistic regression with scaling → ~0.84–0.85 AUC.

### Phase 5 — Models (1 day)
| Model | Notes |
|---|---|
| Logistic Regression | interpretable coefficients — the business **needs** this one |
| Random Forest | `class_weight="balanced"` |
| Gradient Boosting / XGBoost / LightGBM | usually the AUC winner |
| Optional | SMOTE **inside** CV folds only (`imblearn.Pipeline`) |

### Phase 6 — Validation (2 h)
- `StratifiedKFold(5, shuffle=True, random_state=42)`; report mean ± std of ROC-AUC **and** PR-AUC.
- Calibrate probabilities (`CalibratedClassifierCV`) before choosing a threshold — the threshold math only works on calibrated scores.
- Sweep the threshold 0.1 → 0.9, plot precision/recall/F1 vs threshold, pick one using the cost matrix.

### Phase 7 — Evaluation (1 day — the deliverable)
- ROC curve, PR curve, confusion matrix **at your chosen threshold**.
- SHAP or coefficient table → the three drivers the retention team can act on (contract type, tenure, fibre + high bill).
- **Expected-value calculation:** with threshold t, precision p, recall r and 1,000 contacted customers → how many churners caught, how much saved, what the offers cost.
- Segment analysis: does the model work better for month-to-month than two-year customers?

**Output:** `reports/results.md` + one slide-style summary table.

### Phase 8 — Extend
- Add `class_weight` vs SMOTE vs undersampling comparison (same folds, one table).
- Optional: write the scoring function for [project 10](../10-ship-it-deployment/README.md) (`POST /churn` → probability).

---

## 4. Evaluation protocol

- **Primary:** ROC-AUC. **Secondary:** PR-AUC, recall @ chosen threshold, precision @ chosen threshold.
- **Never** report accuracy as the headline: 73.46% is free.
- **Split:** stratified 5-fold CV; hold out 20% for the final number. If you use SMOTE, resample **only** the training fold.
- **Leakage traps:** SMOTE before splitting; scaling before splitting; encoding `TotalCharges` from post-hoc data; using `customerID` (it correlates with row order in some copies).

---

## 5. Reference results — what other people got

| Approach | Accuracy | F1 | ROC-AUC | Source |
|---|---|---|---|---|
| Logistic Regression | 85.15% | 0.7076 | **0.9093** | [Published model comparison](https://iaj.aktuaris.or.id/index.php/iaj/article/download/25/13/369) |
| Random Forest | 85.62% | 0.7008 | **0.8909** | same |
| XGBoost | 85.05% | 0.7030 | **0.9021** | same |
| "Predict everyone stays" | **73.46%** | 0.00 | 0.50 | dataset class balance ([counts](https://github.com/sachindew27/telecom-churn-prediction)) |

> Note how tightly the three models cluster: 85% accuracy / 0.89–0.91 AUC is the realistic ceiling for this feature set. Published 95%+ accuracies for this dataset are almost always leaking `TotalCharges` or `tenure`-derived information.

---

## 6. Where you should land

| Band | ROC-AUC | What it means |
|---|---|---|
| Baseline | 0.50 | random / majority class |
| Weak | 0.80–0.84 | a few features, no tuning |
| Good | 0.85–0.88 | clean pipeline, one-hot, logistic |
| Strong | 0.89–0.91 | gradient boosting, tuned |
| Suspicious | > 0.95 | leak (check `TotalCharges`, `tenure`) |

---

## 7. Deliverables

- [ ] Business framing with a written cost matrix
- [ ] EDA with the tenure/churn curve
- [ ] Model comparison table (LR / RF / GBM, ± SMOTE) on identical folds
- [ ] Calibration curve + threshold selection plot
- [ ] Confusion matrix at the chosen threshold
- [ ] Expected-saves calculation per 1,000 contacted customers
- [ ] SHAP summary with three actionable drivers

## 8. Common mistakes

1. Headline accuracy of 85% with no baseline → meaningless without the 73.46% floor.
2. SMOTE applied to the whole dataset before splitting → AUC inflated by 0.05+.
3. Choosing 0.5 as the threshold out of habit.
4. Treating `TotalCharges` as numeric without handling the 11 blanks.
5. Ignoring that `tenure` is the dominant feature → retention insight is "act in month 1–6".
