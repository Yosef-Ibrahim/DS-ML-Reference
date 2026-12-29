# 01 — Titanic: Who Survived?

| | |
|---|---|
| **Task** | Binary classification |
| **Target** | `Survived` (0 = died, 1 = survived) |
| **Metric** | Accuracy (Kaggle's metric) |
| **Difficulty** | ⭐ — first complete pipeline |
| **Time** | 1–2 days |
| **Stage** | [ML](../../Learning%20Resources/README.md) · [Python §2](../../Learning%20Resources/README.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟦 Data Analysis (●) · 🟩 Data Science (●) · 🟨 data-engineering (○) · 🟥 ML Engineering (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟦 **Data analyst** | survival by sex/class/family, the "why" (women and children first) | `notebooks/01_eda.ipynb`, three hypotheses written before modelling |
| 🟩 **Data scientist** | baseline → logistic → forest, stratified CV, per-class metrics | CV table (mean ± std), confusion matrix, permutation importance |
| 🟨 **Data engineer** (light) | one importable cleaning function, fixed dtypes, documented missing-value policy | `src/data.py`, note on why `Cabin` becomes `HasCabin` |
| 🟥 **ML engineer** (light) | a saved `Pipeline` that a service could load | `models/titanic.joblib` — the input to [project 10](../10-ship-it-deployment/) |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Python syntax, functions, files | [Learning Resources §2](../../Learning%20Resources/README.md) | you write `src/data.py`, not just notebook cells |
| Pandas filtering/groupby, NumPy arrays | [`Pandas_Reference.md`](../../Libraries/Pandas/Pandas_Reference.md) · [`NumPy_Reference.md`](../../Libraries/NumPy/NumPy_Reference.md) | every EDA step and feature is a DataFrame operation |
| EDA checklist (missing, cardinality, groupby) | [`EDA_Methods_Reference.md`](../../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) | the project is 70% EDA on 891 rows |
| Train/test split, cross-validation, leakage | [Learning Resources §5](../../Learning%20Resources/README.md) | with 891 rows, one bad split decides your score |
| Imputation and scaling basics | [§4 → Feature engineering](../../Learning%20Resources/README.md) | `Age` is 20% missing; scaling must stay inside the pipeline |

---

## 1. Problem

Given a passenger's ticket class, sex, age, family size, fare and port of embarkation, predict whether they survived the sinking of the Titanic.

The point of this project is **not** the score — 891 rows cannot support a serious model. The point is to do every step once, end to end, on a dataset small enough that you can read every row: load → explore → clean → engineer → baseline → model → cross-validate → submit → write up.

**Deliverable:** a notebook plus a short README that explains *which* features mattered and *why* (the historical story matters here: women and children first, first class had priority access to lifeboats).

---

## 2. Dataset

| | |
|---|---|
| **Source** | [kaggle.com/competitions/titanic/data](https://www.kaggle.com/competitions/titanic/data) |
| **Files** | `train.csv` (891 × 12), `test.csv` (418 × 11), `gender_submission.csv` (format example) |
| **Target** | `Survived` — 549 died (61.6%), 342 survived (38.4%) |
| **Columns** | `PassengerId`, `Pclass`, `Name`, `Sex`, `Age`, `SibSp`, `Parch`, `Ticket`, `Fare`, `Cabin`, `Embarked` |
| **Missing** | `Age` ~20%, `Cabin` ~77%, `Embarked` 2 rows |
| **Access** | Kaggle account → Join competition → download, or `kaggle competitions download -c titanic` |
| **Licence** | Public domain (Kaggle competition data) |

Local layout:

```
01-titanic-survival/
└── data/
    ├── train.csv
    ├── test.csv
    └── gender_submission.csv
```

---

## 3. A → Z Roadmap

### Phase 0 — Setup (30 min)
- `python -m venv .venv`, `pip install pandas numpy scikit-learn matplotlib seaborn jupyter`.
- Create the folder structure from [`projects/CURRICULUM.md`](../README.md).
- Freeze versions into `requirements.txt`. Set `RANDOM_STATE = 42` once, in one place.

**Output:** repo skeleton + `requirements.txt`.

### Phase 1 — First look (1 h)
- `df.shape`, `df.info()`, `df.describe()`, `df.isna().sum()`, `df.duplicated().sum()`.
- Survival rate by `Sex`, by `Pclass`, by `Sex` × `Pclass`. Plot all three.
- Write down three hypotheses before modelling. Example: "female + 1st class → survival > 90%".

**Output:** `notebooks/01_eda.ipynb` with the three plots and the hypotheses as markdown.

### Phase 2 — Cleaning (1 h)
- `Age`: impute **median within `Pclass` × `Sex`** (not the global median — age differs by class).
- `Embarked`: fill the 2 missing with the mode (`'S'`).
- `Cabin`: don't impute. Convert to `HasCabin` (0/1) and *drop* the raw column. 77% missing means the *absence* is the signal (1st class passengers have cabins recorded).
- `Fare`: one zero value (a crew member) → inspect, then leave or median-fill.

**Output:** `src/data.py::load_and_clean()` — importable, not notebook-only.

### Phase 3 — Features (1–2 h)
| Feature | How |
|---|---|
| `Title` | regex `([A-Za-z]+)\.` on `Name` → Mr/Mrs/Miss/Master/Rare |
| `FamilySize` | `SibSp + Parch + 1` |
| `IsAlone` | `FamilySize == 1` |
| `HasCabin` | `Cabin.notna()` |
| `FarePerPerson` | `Fare / FamilySize` |
| `AgeBand` | `pd.cut(Age, [0,12,18,35,60,100])` |
| `Deck` | first letter of `Cabin` (keep as a category, high cardinality) |

Drop `PassengerId`, `Name`, `Ticket`, `Cabin` after extraction.

**Output:** `src/features.py::build_features()` + a table of feature → rationale.

### Phase 4 — Baseline (30 min)
`DummyClassifier(strategy="most_frequent")` → 61.6%. Then `LogisticRegression` with sex + class only → ~78%.

You cannot judge any later model without these two numbers printed first.

### Phase 5 — Models (2–3 h)
Train, in this order, with the *same* preprocessing:
1. Logistic Regression (scaled numerics, one-hot categoricals) — interpretable baseline.
2. Random Forest.
3. Gradient Boosting / HistGradientBoosting.

Use a `ColumnTransformer` + `Pipeline` so scaling and encoding are fitted **inside** each CV fold.

**Output:** `src/train.py` that prints CV mean ± std for each model.

### Phase 6 — Validation (1 h)
- `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` → report mean and std.
- `cross_val_score` on accuracy **and** ROC-AUC (AUC is more stable at this size).
- Tune 3–5 hyperparameters with `GridSearchCV` — not 30.
- Check the learning curve: does adding data help? With 891 rows, it plateaus fast.

### Phase 7 — Evaluation (1 h)
- Confusion matrix, precision/recall **per class**, ROC curve.
- Permutation importance (more trustworthy than `.feature_importances_` on small data).
- Error analysis: list the 10 passengers you got most confidently wrong and explain them in one sentence each.

**Output:** `reports/results.md` with your CV and public-leaderboard score.

### Phase 8 — Submit & document (1 h)
- Write `submission.csv`, submit, record the score.
- README: question → data → method → **score vs the reference bands in §6** → limitations.

---

## 4. Evaluation protocol

- **Metric:** accuracy (Kaggle). Also report ROC-AUC for yourself.
- **Split:** 5-fold stratified CV on `train.csv`; the 418-row `test.csv` is your only true hold-out — **never** tune against leaderboard feedback (that is how people end up with public 0.83 / private 0.75).
- **Leakage traps here:** imputing `Age` or scaling `Fare` *before* splitting; using `Ticket` prefixes that encode cabin location; treating `PassengerId` as a feature.

---

## 5. Reference results — what other people got

| Approach | Score | Metric | Source |
|---|---|---|---|
| Ordinary "good" leaderboard result | **~0.77–0.80** | accuracy | [Leaderboard analysis](https://fertmeneses.github.io/titanic-ML-from-disaster) |
| Random Forest + feature engineering + tuning | **0.81100** | public LB accuracy | [Kaggle notebook](https://www.kaggle.com/code/kushal1506/titanic-81-1-leader-board-score-guaranteed/notebook) |
| Random Forest | **0.81578** | public LB accuracy | [Kaggle notebook](https://www.kaggle.com/code/rakkesharv/titanic-competition-with-random-forest-top-2/notebook) |
| WCG + XGBoost (uses surname/family grouping — **not** a normal model) | **0.85167** | public LB accuracy | [Kaggle notebook](https://www.kaggle.com/code/cdeotte/titanic-wcg-xgboost-0-84688/notebook) |
| Leaderboard top (snapshot) | **1.00000** | accuracy | [Kaggle leaderboard](https://www.kaggle.com/competitions/titanic/leaderboard) — **label recovery / probing, ignore** |

---

## 6. Where you should land

| Band | Accuracy | What it means |
|---|---|---|
| Baseline | 0.616 | "everyone died" — your floor |
| First honest attempt | 0.76–0.78 | logistic regression, sex + class |
| Good | 0.79–0.81 | engineered features + a tree model, clean CV |
| Competitive (honest) | 0.82–0.83 | careful CV, no leaderboard tuning |
| Suspicious | > 0.85 | you are using leaked labels (family-name matching) |

Compare your **CV** score to these, not your public LB score — the public set is 418 rows, so ±1 passenger = ±0.24%.

---

## 7. Code (runnable)

The pipeline that produced the numbers above lives in `src/`:

| File | Purpose |
|---|---|
| `src/data.py` | Load `data/titanic.csv`, impute age/fare/embarked |
| `src/features.py` | `family_size`, `is_alone`, and the sklearn preprocessing pipeline |
| `src/train.py` | 5-fold CV for 3 models, trains the final forest, writes `reports/results.md` |
| `src/evaluate.py` | Held-out confusion matrix and classification report |
| `data/titanic.csv` | 891 rows (Kaggle source, public domain) |
| `requirements.txt` | pandas, scikit-learn, numpy |

```bash
pip install -r requirements.txt
python src/train.py      # writes reports/results.md and models/titanic.pkl
python src/evaluate.py   # held-out confusion matrix
```

`models/titanic.pkl` is gitignored (regenerate with `train.py`).

## 7. Deliverables

- [ ] `notebooks/01_eda.ipynb` — hypotheses + plots
- [ ] `src/data.py`, `src/features.py`, `src/train.py`, `src/evaluate.py`
- [ ] Pipeline saved as `models/titanic.joblib` (for project 10)
- [ ] `reports/results.md` — CV mean ± std, LB score, per-class metrics
- [ ] README with the "why" (women/children/class) and limitations

## 8. Common mistakes

1. Filling `Age` with the global median → loses the class signal.
2. Tuning until the public LB improves → private score collapses.
3. Using `Ticket`/`PassengerId` as numeric features.
4. Reporting one CV number instead of mean ± std on 891 rows.
5. Including `Cabin` one-hot with 147 levels on 891 rows — memorises.
