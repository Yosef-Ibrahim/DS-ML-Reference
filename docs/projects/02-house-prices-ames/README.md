# 02 — House Prices: Advanced Regression (Ames)

| | |
|---|---|
| **Task** | Regression with heavy feature engineering |
| **Target** | `SalePrice` (modelled as `log1p`) |
| **Metric** | RMSE on `log1p(SalePrice)` |
| **Difficulty** | ⭐⭐ |
| **Time** | 4–6 days |
| **Stage** | [ML §5](../../Learning%20Resources/README.md) · after [Pandas](../../Libraries/Pandas/Pandas_Reference.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟦 Data Analysis (●) · 🟩 Data Science (●) · 🟨 data-engineering (○) · 🟥 ML Engineering (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟦 **Data analyst** | the 81-column dictionary, missing-value semantics, target distribution | `reports/column_dictionary.md`, skew table before/after `log1p` |
| 🟩 **Data scientist** | ordinal encoding, engineered features, cross-validated log-RMSE | `feature_engineering.md` + CV table per model family |
| 🟨 **Data engineer** (light) | one deterministic cleaning path train → test, no fit-on-test leakage | `src/data.py::clean()`, documented grain (one row per house) |
| 🟥 **ML engineer** (light) | the final pipeline packaged with its encoder | `models/house_prices.joblib` |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Pandas: dtypes, `fillna`, `pd.cut`, merge | [`Pandas_Reference.md`](../../Libraries/Pandas/Pandas_Reference.md) | 80 mixed-type columns; every transform is pandas work |
| Distributions, skew, log transforms | [data-science/statistics](../../data-science/statistics/README.md) · [Learning Resources §1](../../Learning%20Resources/README.md) | the target is right-skewed and must be modelled in log space |
| Feature engineering (encode → transform → bin) | [§4 → Feature engineering](../../Learning%20Resources/README.md) | this project *is* feature engineering; the model is the easy part |
| Regularisation (Ridge/Lasso) and CV tuning | [§5](../../Learning%20Resources/README.md) · [`machine-learning/iti/`](https://github.com/Yosef-Ibrahim/DS-ML-Reference/tree/main/machine-learning/iti) | 1,460 rows × 300+ encoded features overfits instantly |
| Matplotlib/Seaborn for target and residual plots | [`Matplotlib_Seaborn_Reference.md`](../../Libraries/Matplotlib%20and%20Seaborn/Matplotlib_Seaborn_Reference.md) | you cannot justify a transform you never plotted |

---

## 1. Problem

Predict the sale price of a house in Ames, Iowa from 79 explanatory variables describing almost every aspect of it: lot shape, roof style, basement quality, garage, porch, neighbourhood, sale condition.

This is the **feature-engineering project**. The dataset is deliberately dirty in the way real tabular data is: 80 columns of mixed dtypes, 19 columns with missing values, ordinal categories encoded as text (`Ex`, `Gd`, `TA`, `Fa`, `Po`) that carry *order* you must not throw away, and a target skewed by expensive outliers.

**Deliverable:** a model with a documented log-RMSE, a feature-importance / coefficient story, and a `feature_engineering.md` explaining every transformation.

---

## 2. Dataset

| | |
|---|---|
| **Source** | [kaggle.com/competitions/house-prices-advanced-regression-techniques/data](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data) |
| **Files** | `train.csv` (1,460 × 81), `test.csv` (1,459 × 80), `data_description.txt` |
| **Target** | `SalePrice` — median ~$163k, range $35k–$755k, right-skewed |
| **Missing** | 19 columns; `PoolQC`/`MiscFeature`/`Alley` > 90% missing (that's "doesn't have one", not "unknown") |
| **Ordinal columns** | `ExterQual`, `KitchenQual`, `BsmtQual`, `GarageQual`, `HeatingQC`, … (Ex > Gd > TA > Fa > Po) |
| **Access** | Kaggle → Join competition → download, or `kaggle competitions download -c house-prices-advanced-regression-techniques` |
| **Licence** | Competition data (Ames Housing, De Cock 2011), public for learning |

**Always read `data_description.txt` first.** Half the battle is knowing that `NA` in `PoolQC` means "no pool" while `NA` in `LotFrontage` means "unknown measurement".

---

## 3. A → Z Roadmap

### Phase 0 — Setup (30 min)
Folder skeleton, venv, `requirements.txt` (pandas, numpy, scikit-learn, xgboost, lightgbm, matplotlib, seaborn, jupyter).

### Phase 1 — Understand the data (1 day)
- Read `data_description.txt` end to end. Build a spreadsheet of all 81 columns: dtype, meaning, missing%, and whether `NA` means "none" or "unknown".
- `train.describe(include='all').T` and a missing-value bar chart.
- Target: histogram, `log1p` histogram, skew/kurtosis. Decide: model `log1p(SalePrice)`.
- Correlations with the target: `GrLivArea`, `OverallQual`, `GarageCars`, `TotalBsmtSF`, `YearBuilt` should top the list. Confirm.

**Output:** `notebooks/01_eda.ipynb` + a column dictionary you can hand to someone else.

### Phase 2 — Cleaning (half day)
- `NA` → `"None"` / `0` for the "doesn't have one" columns (`PoolQC`, `Alley`, `Fence`, `MiscFeature`, `Garage*`, `Bsmt*`, `FireplaceQu`).
- `LotFrontage` → median **by `Neighborhood`** (lot sizes cluster by area).
- `Electrical` (1 row), `MasVnrArea` → mode / 0.
- Outliers: `GrLivArea > 4000 & SalePrice < 300000` → 2 famous rows; drop them from training and say why.
- Fix known data quirks: `GarageYrBlt` = 2207, `YearRemodAdd` < `YearBuilt`.

**Output:** `src/data.py::clean()`.

### Phase 3 — Feature engineering (2 days — the heart of the project)
| Family | Examples |
|---|---|
| **Ordinal → integer** | `ExterQual` Ex/Gd/TA/Fa/Po → 5/4/3/2/1 (use a dict, keep the order) |
| **Nominal → one-hot** | `Neighborhood`, `MSZoning`, `SaleType` (rare levels → `"Rare"`) |
| **Totals** | `TotalSF = TotalBsmtSF + 1stFlrSF + 2ndFlrSF`, `TotalBath`, `TotalPorchSF` |
| **Ages** | `HouseAge = YrSold - YearBuilt`, `RemodAge = YrSold - YearRemodAdd`, `IsNew`, `IsRemodeled` |
| **Flags** | `HasPool`, `Has2ndFloor`, `HasGarage`, `HasFireplace` |
| **Ratios** | `SF_per_Room`, `GarageArea_per_Car` |
| **Quality sums** | weighted sum of the `*Qual` columns |

Log-transform skewed numeric features (`LotArea`, `1stFlrSF`, `GrLivArea`) — but **not** ones containing 0. Verify with skew before/after.

**Output:** `src/features.py` + `feature_engineering.md` (one row per feature: what, why, effect on CV).

### Phase 4 — Baseline (2 h)
- `DummyRegressor(strategy="mean")` → RMSE ≈ 0.399 log units.
- `LinearRegression` on a clean numeric subset → ≈ 0.16–0.20.
- Ridge with one-hot everything → ≈ 0.14–0.16.

### Phase 5 — Models (1 day)
- **Ridge / Lasso / ElasticNet** on the engineered matrix (fast, needs scaling).
- **Random Forest** (no scaling).
- **XGBoost / LightGBM** (usually the winner here).
- **Stacking/blending** of the best 2–3 (small weight to the linear model usually helps).

**Output:** `src/train.py` printing 5-fold CV log-RMSE per model.

### Phase 6 — Validation (half day)
- `KFold(5, shuffle=True, random_state=42)` on `log1p` target, RMSE computed in log space (that's Kaggle's metric).
- Also report RMSE in **dollars** after `expm1` — much easier to explain.
- Watch the gap between CV and the public LB: a big gap = overfitting the fold structure.
- Target encoding for `Neighborhood` **inside** CV folds only.

### Phase 7 — Interpret (half day)
- SHAP values (tree models) → top 15 features, beeswarm plot.
- Partial dependence for `OverallQual` and `GrLivArea`.
- Coefficient table for the Ridge model: which features push price up/down.

### Phase 8 — Ship (half day)
`reports/results.md` with CV log-RMSE, dollar RMSE, LB score, and a paragraph on what drives price. Save the pipeline to `models/house_prices.joblib`.

---

## 4. Evaluation protocol

- **Metric:** RMSE of `log1p` predictions vs `log1p` truth. Lower is better.
- **Why log:** the target is right-skewed; log makes the error relative (a $10k miss on a $100k house ≠ on a $500k house).
- **Split:** 5-fold CV; `test.csv` is untouched until the final submission.
- **Leakage traps:** target encoding fitted outside folds; imputing with statistics computed on train+test; using `SalePrice`-derived features (none here, but people invent them); including the 2 outlier rows after tuning on them.

---

## 5. Reference results — what other people got

| Approach | Score | Metric | Source |
|---|---|---|---|
| Cited "top submissions" range | **0.10–0.12** *(approximate)* | log-RMSE | [Published project report](https://github.com/Bashkeel/House-Prices) |
| Ridge/Lasso/XGBoost ensemble | **0.12220** | test RMSE | [Published project report](https://github.com/Bashkeel/House-Prices/blob/master/House%20Prices.md) |
| Feature-engineered blend | **0.12143** | public LB | [Kaggle notebook](https://www.kaggle.com/code/mehmetburakalbayrak/house-prices-v2-improved-features-0-121) |
| Huber gradient boosting | **0.13153 CV / 0.12728 public** | log-RMSE | [Kaggle discussion](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/discussion/753304) |
| Leaderboard top (snapshot) | **0.00000** | log-RMSE | [Kaggle leaderboard](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/leaderboard) — **label recovery, ignore** |

---

## 6. Where you should land

| Band | log-RMSE | What it looks like |
|---|---|---|
| Baseline | 0.399 | predict the mean |
| Naive | 0.18–0.22 | linear model, raw columns, no feature work |
| Decent | 0.15–0.17 | cleaned, one-hot, Ridge |
| Strong | 0.13–0.14 | engineering + gradient boosting |
| Competitive | 0.11–0.12 | + blend, target encoding, careful CV |
| Impossible | < 0.10 | label recovery, not modelling |

Dollar intuition: 0.13 log-RMSE ≈ ±13% typical error on a house price.

---

## 7. Deliverables

- [ ] Column dictionary (81 rows) with NA semantics
- [ ] `feature_engineering.md` — every transform with its justification
- [ ] CV table: baseline → linear → tree → boosted → blend
- [ ] SHAP summary + partial dependence plots in `reports/figures/`
- [ ] `models/house_prices.joblib` + `submission.csv`
- [ ] README with dollar RMSE and a "what drives price in Ames" paragraph

## 8. Common mistakes

1. Dropping all rows with `NA` → you delete 90% of the data.
2. Treating `Ex/Gd/TA/Fa/Po` as unordered one-hot → throws away real information.
3. Not log-transforming the target → a few $700k houses dominate the loss.
4. Fitting the scaler/imputer on train + test together.
5. Chasing the LB: 1,459 test rows, so ~0.005 log-RMSE is noise.
6. Forgetting `expm1` when reporting dollars (predictions are in log space).
