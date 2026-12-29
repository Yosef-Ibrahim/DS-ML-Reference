# 03 — California Housing (the canonical end-to-end project)

| | |
|---|---|
| **Task** | End-to-end regression, then serving |
| **Target** | `MedHouseVal` — median house value, in $100,000 units |
| **Metric** | RMSE (dollars) |
| **Difficulty** | ⭐⭐ |
| **Time** | 3–4 days |
| **Stage** | [ML §5](../../Learning%20Resources/README.md) · [NumPy](../../Libraries/NumPy/NumPy_Reference.md) · [Matplotlib/Seaborn](../../Libraries/Matplotlib%20and%20Seaborn/Matplotlib_Seaborn_Reference.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟩 Data Science (●) · 🟥 ML Engineering (●) · 🟦 Data Analysis (○) · 🟨 data-engineering (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟩 **Data scientist** | stratified split, preprocessing pipeline, model comparison, grid search | `src/train.py`, CV table (linear → tree → forest → tuned) |
| 🟦 **Data analyst** | the geographic story: the coastline plot coloured by price | `reports/figures/california_price_map.png` |
| 🟥 **ML engineer** | a loadable artifact plus a CLI that predicts from a CSV | `models/california.joblib` + `predict.py` (input for [project 10](../10-ship-it-deployment/README.md)) |
| 🟨 **Data engineer** (light) | reproducible fetch (`fetch_california_housing`), no data committed to git | one-line load, documented schema |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| NumPy array/vector thinking | [`NumPy_Reference.md`](../../Libraries/NumPy/NumPy_Reference.md) | distance features and ratios are vector operations |
| scikit-learn: `train_test_split`, `Pipeline`, `ColumnTransformer`, `GridSearchCV` | [§5](../../Learning%20Resources/README.md) · [`machine-learning/iti/Machine learning/Codes`](https://github.com/Yosef-Ibrahim/DS-ML-Reference/tree/main/machine-learning/iti) | this project is a pipeline-building exercise before it is a modelling one |
| RMSE vs MAE, residual analysis | [§1 applied statistics](../../Learning%20Resources/README.md) | the metric choice is argued in the README, with residuals to back it |
| Git basics (branch, commit, ignore) | [§3](../../Learning%20Resources/README.md) | you will iterate on 20 model configs; unversioned notebooks lose the winner |
| Matplotlib geo plotting, colour scales | [`Matplotlib_Seaborn_Reference.md`](../../Libraries/Matplotlib%20and%20Seaborn/Matplotlib_Seaborn_Reference.md) | the EDA argument is a map |

---

## 1. Problem

Predict the median house value of a California district from 1990 census features: median income, house age, average rooms, average bedrooms, population, average occupancy, latitude and longitude.

This is the project Chapter 2 of *Hands-On Machine Learning* (Géron) walks through, and it is the best first "real" project because it forces the entire professional workflow: stratified sampling on an engineered feature, geographic visualisation, a train/test split you promise not to touch, preprocessing pipelines, and a **saved model you can serve**. Its published numbers are also the most widely reproduced in ML education, which makes it the easiest project in this repo to benchmark against.

**Deliverable:** a trained pipeline + a `predict.py` CLI + a report comparing your RMSE to Géron's published values.

---

## 2. Dataset

| | |
|---|---|
| **Source (easiest)** | `sklearn.datasets.fetch_california_housing()` → bundled with scikit-learn, downloads nothing |
| **Source (original)** | [StatLib archive](https://lib.stat.cmu.edu/datasets/houses.zip) |
| **Docs** | [sklearn.datasets.fetch_california_housing](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html) |
| **Size** | 20,640 rows × 8 features |
| **Features** | `MedInc`, `HouseAge`, `AveRooms`, `AveBedrms`, `Population`, `AveOccup`, `Latitude`, `Longitude` |
| **Target** | `MedHouseVal` — median house value per district, **in $100,000s** (so 2.5 = $250,000) |
| **Missing values** | none — the cleaning lesson here is *feature* engineering, not imputation |
| **Licence** | Public (1990 U.S. census, StatLib) |

```python
from sklearn.datasets import fetch_california_housing
data = fetch_california_housing(as_frame=True)
df = data.frame          # 20,640 × 9 (8 features + target)
```

⚠️ The target is **capped at 5.00001** ($500,001) — districts above $500k are all recorded as 500k. This creates the famous horizontal line in scatter plots and is a real limitation to discuss.

---

## 3. A → Z Roadmap

### Phase 0 — Frame the problem (30 min)
Write the business frame in the README: a district-level price forecast used for investment screening. State the metric and why: RMSE, because large errors are disproportionately expensive.

### Phase 1 — EDA (2 h)
- Histograms of every feature; note `MedInc`, `AveOccup`, `Population` are long-tailed.
- Scatter `Longitude/Latitude` coloured by `MedHouseVal` → the California coast shape appears; this one plot motivates everything that follows.
- Correlation matrix; `MedInc` vs target is the strongest (~0.69).
- Confirm the target cap at 5.00001 and write it down as a limitation.

**Output:** `notebooks/01_eda.ipynb`.

### Phase 2 — Stratified split (1 h — the step most people skip)
- Engineer `income_cat = pd.cut(MedInc, [0,1.5,3,4.5,6,np.inf], labels=[1..5])`.
- `train_test_split(..., stratify=income_cat)` → 80/20, `random_state=42`.
- Delete `income_cat` so the model never sees it.
- Verify the test set's income distribution matches the full data.

**Why:** a random split on 20k rows usually works, but stratified sampling is the habit that saves you on smaller/rarer targets.

### Phase 3 — Geographic features (2 h)
- `Latitude`/`Longitude` → distances to the coast (San Francisco, Los Angeles, San Diego, Sacramento) via the haversine formula.
- `rooms_per_household = AveRooms` (already), `bedrooms_ratio = AveBedrms / AveRooms`, `population_per_household = Population / AveOccup`.
- Cluster coordinates with KMeans (k=10–20) and add `cluster_distance` — cheap and effective.

**Output:** `src/features.py`.

### Phase 4 — Preprocessing pipeline (1 h)
```python
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
```
Wrap in a `ColumnTransformer` (numeric passthrough for tree models, scaled for linear). **Fit inside CV** via `Pipeline` — Géron's chapter is explicit about this.

### Phase 5 — Baselines and models (1 day)
| Order | Model | Expect |
|---|---|---|
| 1 | `DummyRegressor` | ~$90k |
| 2 | Linear Regression | ~$69k |
| 3 | Decision Tree | ~$71k (overfits: train RMSE ≈ 0) |
| 4 | Random Forest | ~$50k |
| 5 | Grid-searched RF | ~$47.7k |
| 6 | HistGradientBoosting / XGBoost | often ~$45–50k |

### Phase 6 — Validation (2 h)
- 10-fold CV (Géron's protocol) for comparability, plus a single held-out test evaluation at the end.
- Grid search `n_estimators`, `max_features` for the forest (`max_features=8, n_estimators=30` is Géron's tuned result — a suspiciously small forest that still beats the linear model by $20k).
- Learning curve: does more data help? Yes, it flattens around 10k rows.

### Phase 7 — Evaluation (1 h)
- Test RMSE in dollars (`* 100_000`).
- Residual analysis: where does the model fail? Coastal districts and the $500k cap.
- Feature importance (permutation) → `MedInc`, `Longitude`, `Latitude`, `AveRooms`.
- Compare against §5 table, row by row.

### Phase 8 — Serve (2 h)
- `joblib.dump(final_pipeline, "models/california.joblib")`.
- `predict.py` CLI: reads a CSV, loads the pipeline, writes predictions + a printed RMSE if labels exist.
- This artifact is the input for [project 10](../10-ship-it-deployment/README.md).

---

## 4. Evaluation protocol

- **Metric:** RMSE in dollars. Report CV mean ± std **and** the final test RMSE.
- **Split:** stratified 80/20 on `income_cat`, then 10-fold CV on the 80%.
- **Leakage traps:** fitting `StandardScaler`/imputer outside the pipeline; using the test set during grid search; building KMeans clusters on train+test together (fit the clusterer on train only).

---

## 5. Reference results — what other people got

| Approach | RMSE | Notes | Source |
|---|---|---|---|
| Linear Regression | **$69,052** | 10-fold CV | [Géron Ch. 2 notebook](https://machine-learning-apps.github.io/hands-on-ml2/02_end_to_end_machine_learning_project) |
| Decision Tree | **$71,408** | 10-fold CV (train RMSE = 0 → overfit) | same |
| Random Forest | **$50,182** | 10-fold CV | same |
| **Tuned Random Forest** (`max_features=8`, `n_estimators=30`) | **$47,730** | held-out test | [same notebook](https://notebook.community/ageron/ml-notebooks/02_end_to_end_machine_learning_project) |
| Random Forest (paper, K-fold) | **$49,642** | different protocol | [Sigit & Putra 2024](https://wsj.westsciences.com/index.php/wsist/article/download/1021/1043/6880) |
| Linear Regression | **$67,787** | test set | [GitHub comparison](https://github.com/jmuzquiz/HousingPriceMachineLearningProject) |
| Random Forest | **$50,820** / tuned **$50,307** | test set | same |
| XGBoost | **≈ $38,220** | target-scale units (0.3822) | [Medium project](https://medium.com/@tejus05/california-housing-price-prediction-an-end-to-end-machine-learning-project-example-6d1a56c6c248) *(protocol unclear — treat as reported, not comparable)* |

---

## 6. Where you should land

| Band | RMSE | Model |
|---|---|---|
| Baseline | ~$90k | predict the mean |
| Naive | ~$69k | linear regression |
| Solid | ~$50k | random forest |
| Strong | ~$47–48k | tuned forest / gradient boosting |
| Competitive | < $45k | geo features + KMeans + boosting + blend |

Anything below ~$30k on this dataset means the target cap or a leak got you — check the residual plot for the flat 5.00001 line.

---

## 7. Deliverables

- [ ] `notebooks/01_eda.ipynb` with the geographic scatter coloured by price
- [ ] `src/features.py` (geo distances, ratios, clusters)
- [ ] `src/train.py` (pipeline + grid search, reproducible)
- [ ] `src/evaluate.py` (test RMSE + residual plots)
- [ ] `models/california.joblib`, `predict.py`
- [ ] `reports/results.md` — your numbers next to Géron's table
- [ ] README with the target-cap limitation

## 8. Common mistakes

1. Forgetting the target is in $100k units → report "2.06 RMSE" as if it were dollars.
2. Ignoring the 5.00001 cap → unexplained residuals forever.
3. Scaling before the split.
4. Using `AveRooms`/`AveOccup` raw without noticing extreme districts (one district has `AveOccup` ≈ 1243).
5. Reporting training RMSE for a decision tree and concluding it's perfect.
