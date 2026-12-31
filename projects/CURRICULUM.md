# 🛠️ Projects — multi-track, A to Z

> **📍 You are here:** Home → 🛠️ Projects → Curriculum  
> **🔙 Before you:** [Projects Index](./README.md)  
> **▶️ Next step:** pick a project in the table below → follow its §0 “Study this first” links before you start

Ten projects, each written as a **complete build sheet**: the problem, the dataset (with a link), every phase from setup to deployment, the evaluation protocol, and **what other people actually scored on the same dataset**.

**What changed in this refactor.** Each project used to sit inside a single track (a Titanic notebook is "an ML project"). Real work isn't like that: a churn model is a *data analyst's* cost matrix, a *data scientist's* model, a *data engineer's* clean table and an *ML engineer's* endpoint. So every project file now opens with **§0 — Tracks, roles & prerequisites**:

| §0 part | What it answers |
|---|---|
| **Tracks** | which of the five disciplines this project actually exercises (● primary, ○ involved) |
| **Who does what** | the role → responsibility → artifact table, so you know what "you" are playing at each step |
| **Study this first** | the prerequisites, each hyperlinked to the material that teaches it, and *why* this project needs it |

**The rule:** a prerequisite is a gate, not a suggestion. If you can't yet read a table joined across two keys, project 05's time-based split will teach you nothing. Follow the link, build the small thing, come back.

---

## 🧵 The five tracks

| Track | What it owns | Repo material it draws on | Learn it in |
|---|---|---|---|
| 🟦 **Data Analysis** | framing the question, EDA, SQL, visualisation, the written memo | [`Data analysis using python/Guides`](../Data%20analysis%20using%20python/Guides) · [`data-engineering/03-sql`](../data-engineering/03-sql) · [`Libraries/`](../Libraries) | [Learning Resources §4](../Learning%20Resources/README.md) |
| 🟩 **Data Science** | features, models, cross-validation, metrics, statistics, interpretation | [`machine-learning/iti/`](../machine-learning/iti) · [`data-science/statistics/`](../data-science/statistics) · [`data-science/linear-algebra/`](../data-science/linear-algebra) | [Learning Resources §1 + §5](../Learning%20Resources/README.md) |
| 🟨 **data-engineering** | data contracts, schema, ingestion, quality checks, pipelines, reproducibility | [`data-engineering/`](../data-engineering) | [Learning Resources §4 → tooling](../Learning%20Resources/README.md) |
| 🟥 **ML Engineering / MLOps** | packaging, serving, latency, monitoring, CI, versioning | [project 10](./10-ship-it-deployment/) · [`data-engineering/`](../data-engineering) | [Learning Resources §5 MLOps + §9–§10](../Learning%20Resources/README.md) |
| 🟪 **GenAI / LLM** | chunking, retrieval, prompting, grounded generation, LLM evaluation | [project 09](./09-rag-llm-assistant/) | [Learning Resources §7](../Learning%20Resources/README.md) |
| 🟧 **Automation** (cross-cutting) | turning recurring analysis and checks into scheduled, tested runs | [`automation/projects/`](../automation/projects/) | [Automation Roadmap](../automation/Automation_Roadmap.md) |

---

## 🧭 Project → track matrix

● primary — you produce that track's artifact · ○ involved — you consume or lightly touch it · — not used

| # | Project | 🟦 Analysis | 🟩 Science | 🟨 Engineering | 🟥 ML Eng | 🟪 GenAI |
|---|---|:--:|:--:|:--:|:--:|:--:|
| 01 | [Titanic](./01-titanic-survival/) | ● | ● | ○ | ○ | — |
| 02 | [House Prices (Ames)](./02-house-prices-ames/) | ● | ● | ○ | ○ | — |
| 03 | [California Housing](./03-california-housing/) | ○ | ● | ○ | ● | — |
| 04 | [Telco Churn](./04-telco-churn/) | ● | ● | ○ | ● | — |
| 05 | [Credit Card Fraud](./05-credit-card-fraud/) | ○ | ● | ● | ○ | — |
| 06 | [Image Classification](./06-image-classification/) | ○ | ● | ○ | ● | — |
| 07 | [IMDB Sentiment](./07-imdb-sentiment/) | ○ | ● | ○ | ● | ○ |
| 08 | [Olist SQL + EDA](./08-olist-sql-eda/) | ● | — | ● | — | — |
| 09 | [RAG LLM Assistant](./09-rag-llm-assistant/) | ○ | ● | ● | ● | ● |
| 10 | [Ship It: FastAPI + Docker](./10-ship-it-deployment/) | ○ | ○ | ● | ● | ○ |

**Reading the matrix:** 08 is the pure analyst/engineer project (relational modelling, no model). 09 is the only one that touches all five. 10 has almost no modelling — its whole difficulty is engineering. If a row has two ● in different tracks, the project is intentionally a **hand-off exercise**: the analyst's output or the scientist's model is someone else's input.

---

## 🎭 Roles — who does what, in every project

Each project file names the roles *for that project*. This is the cross-project meaning:

| Role | Owns | Produces | Where it leads |
|---|---|---|---|
| 🟦 **Data analyst** | the question, the clean descriptive picture, the business metric | EDA notebook, SQL answers, charts, one-page memo with recommendations | 08 → 01 → 04 |
| 🟩 **Data scientist** | the baseline, the model, the validation protocol, the interpretation | CV table, metrics vs benchmark, feature importance/SHAP, limitations | 01 → 03 → 04 → 05 |
| 🟨 **Data engineer** | the data contract: schema, keys, types, missing-value policy, reproducible load | `schema.sql`, data-quality audit, ingestion script, documented grain | 08 → 05 → 09 |
| 🟥 **ML engineer** | everything between "model.joblib" and a caller | API + validation, container, tests, latency numbers, monitoring/logging | 03 → 04 → 10 |
| 🟪 **GenAI engineer** | retrieval quality and groundedness | chunking strategy, index, prompt contract, RAGAS report, failure buckets | 07 → 09 |
| 🧑‍💼 **Stakeholder / product** | the decision the model feeds | cost matrix, alert budget, acceptance criteria, go/no-go | 04, 05, 10 |

A portfolio-grade project shows at least **two** role artifacts. That is the point of this refactor: "I trained a model" is one track; "I framed the cost of a false negative, built the model, and shipped it with a latency budget" is a job.

---

## 🗺️ Track paths — which projects to do, in which order

Each path starts from a prerequisite you can close in days, not months.

### 🟦 Data analyst path — no model needed
**08 → 01 (EDA only) → 04 (business framing) → 02 (feature audit)**

| Before you start | Learn it here |
|---|---|
| Python basics, Pandas, NumPy | [Learning Resources §2](../Learning%20Resources/README.md) · [`Pandas_Reference.md`](../Libraries/Pandas/Pandas_Reference.md) |
| SQL up to window functions | [`SQL_Reference.md`](../data-engineering/03-sql/SQL_Reference.md) · SQLBolt / PostgreSQL Exercises in [§4](../Learning%20Resources/README.md) |
| EDA checklist + chart choice | [`EDA_Methods_Reference.md`](../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) · [`Data_Visualization_Guide.md`](../Data%20analysis%20using%20python/Guides/Data_Visualization_Guide.md) |

### 🟩 Data scientist path — the modelling spine
**01 → 03 → 04 → 05 → 02 → 06 / 07**

| Before you start | Learn it here |
|---|---|
| Linear algebra, calculus, probability | [Learning Resources §1](../Learning%20Resources/README.md) · [`data-science/linear-algebra/`](../data-science/linear-algebra) |
| Statistics: distributions, CI, hypothesis tests | [§1 applied statistics](../Learning%20Resources/README.md) · [`data-science/statistics/`](../data-science/statistics) |
| ML algorithms + evaluation | [§5](../Learning%20Resources/README.md) · [`machine-learning/iti/`](../machine-learning/iti) |
| Feature engineering | [§4 → Feature engineering](../Learning%20Resources/README.md) |
| scikit-learn pipelines | [`machine-learning/iti/Machine learning/Codes/3.3_Pipeline`](../machine-learning/iti) |

### 🟨 Data engineer path — pipelines before models
**08 → 05 (data quality + splits) → 09 (ingestion/index) → 10 (container)**

| Before you start | Learn it here |
|---|---|
| Data models, keys, grain | [`Data_Modeling_Databases.md`](../data-engineering/02-data-modeling-and-databases/Data_Modeling_Databases.md) |
| SQL joins, aggregation, windows | [`SQL_Reference.md`](../data-engineering/03-sql/SQL_Reference.md) |
| Docker + orchestration + dbt | [§4 → Data engineering tooling](../Learning%20Resources/README.md) |
| Linux/CLI, git branches | [§3 Git](../Learning%20Resources/README.md) |

### 🟥 ML engineer path — from model to service
**03 → 04 → 10 → 05 → 09**

| Before you start | Learn it here |
|---|---|
| A trained, validated model (any of 01–05) | see the scientist path above |
| HTTP, JSON, status codes | [§10 → FastAPI](../Learning%20Resources/README.md) |
| Docker, containers, compose | [§9](../Learning%20Resources/README.md) |
| Testing, CI, monitoring | [§5 → MLOps](../Learning%20Resources/README.md) |

### 🟪 GenAI path — retrieval-first
**07 → 09**

| Before you start | Learn it here |
|---|---|
| Deep learning basics, embeddings | [§6](../Learning%20Resources/README.md) · [project 06](./06-image-classification/) |
| Transformers conceptually | [§7 → How does ChatGPT work?](../Learning%20Resources/README.md) |
| Evaluation thinking (metrics, failure buckets) | [§1 applied statistics](../Learning%20Resources/README.md) · [project 07](./07-imdb-sentiment/) |

---

## 📚 How each project file is built

| Section | What it gives you |
|---|---|
| **§0 Tracks, roles & prerequisites** | the five-track view, role → artifact table, and the gated prerequisite list with links |
| **1. Problem** | what you predict, for whom, what "done" means |
| **2. Dataset** | direct link, size, columns, target, licence, access notes |
| **3. A → Z roadmap** | phases from environment to deployment, each naming its output artifact **and the role that owns it** |
| **4. Evaluation protocol** | metric, split rules, the specific leakage traps |
| **5. Reference results** | real reported scores from papers, notebooks, textbooks — with sources |
| **6. Where you should land** | score bands: "it works", "strong", "competitive" |
| **7. Deliverables** | the checklist a reviewer would ask for |
| **8. Common mistakes** | the traps that make a project look better or worse than it is |

> **On leaderboard scores:** several Kaggle leaderboards show `1.00000` or `0.00000` at the top. Those recover labels or exploit leaderboard probing; they are *not* achievable by modelling and are flagged as such everywhere below.

---

## 🪜 Project ladder

| # | Project | Tracks | New skill it forces | Difficulty | Time |
|---|---|---|---|---|---|
| 01 | [Titanic](./01-titanic-survival/) | 🟦🟩 | the full pipeline on a forgiving dataset | ⭐ | 1–2 d |
| 02 | [House Prices](./02-house-prices-ames/) | 🟦🟩 | feature engineering, target transforms | ⭐⭐ | 4–6 d |
| 03 | [California Housing](./03-california-housing/) | 🟩🟥 | splits, pipelines, saved artifact | ⭐⭐ | 3–4 d |
| 04 | [Telco Churn](./04-telco-churn/) | 🟦🟩🟥 | business framing, imbalance, explainability | ⭐⭐ | 3–4 d |
| 05 | [Credit Card Fraud](./05-credit-card-fraud/) | 🟩🟨 | PR-AUC, thresholds, cost-sensitive thinking | ⭐⭐⭐ | 4–5 d |
| 06 | [Image Classification](./06-image-classification/) | 🟩🟥 | CNNs: MNIST → F-MNIST → CIFAR-10 | ⭐⭐⭐ | 1–2 wk |
| 07 | [IMDB Sentiment](./07-imdb-sentiment/) | 🟩🟥🟪 | embeddings → RNN → transformer | ⭐⭐⭐ | 1 wk |
| 08 | [Olist SQL + EDA](./08-olist-sql-eda/) | 🟦🟨 | relational modelling, window functions, dashboard | ⭐⭐ | 5–7 d |
| 09 | [RAG LLM Assistant](./09-rag-llm-assistant/) | 🟩🟨🟥🟪 | chunking, retrieval, RAG evaluation | ⭐⭐⭐⭐ | 1–2 wk |
| 10 | [Ship It](./10-ship-it-deployment/) | 🟨🟥 | serving, containerising, testing, documenting | ⭐⭐⭐ | 4–6 d |

---

## 📦 Dataset summary

| Project | Dataset | Size | Target / metric | Link |
|---|---|---|---|---|
| 01 | Titanic | 891 train + 418 test, 12 cols | `Survived` / accuracy | [Kaggle](https://www.kaggle.com/competitions/titanic/data) |
| 02 | House Prices (Ames) | 1,460 × 81 / 1,459 × 80 | `SalePrice` (log) / RMSE | [Kaggle](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data) |
| 03 | California Housing | 20,640 × 8 | median value / RMSE | [sklearn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html) · [StatLib](https://lib.stat.cmu.edu/datasets/houses.zip) |
| 04 | Telco Customer Churn | 7,043 × 21 | `Churn` / ROC-AUC | [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) |
| 05 | Credit Card Fraud (ULB) | 284,807 × 31 (492 frauds) | `Class` / AUPRC | [Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) |
| 06 | MNIST / F-MNIST / CIFAR-10 | 60k+10k / 60k+10k / 50k+10k | class / accuracy | [MNIST](https://yann.lecun.com/exdb/mnist/) · [F-MNIST](https://github.com/zalandoresearch/fashion-mnist) · [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) |
| 07 | IMDB Movie Reviews | 25k + 25k | sentiment / accuracy | [Stanford](https://ai.stanford.edu/~amaas/data/sentiment/) |
| 08 | Olist E-Commerce | ~99k orders, 9 CSVs | (none) — business metrics | [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| 09 | HotpotQA + your docs | 113k questions | RAGAS | [Site](https://hotpotqa.github.io/) · [HF](https://huggingface.co/datasets/hotpotqa/hotpot_qa) |
| 10 | — (reuses 01–05) | — | latency, correctness | — |

---

## 🎯 Quick benchmark wall

| Project | Metric | First attempt | Strong | Competitive | Do **not** compare to |
|---|---|---|---|---|---|
| Titanic | accuracy | 0.76–0.78 | 0.79–0.81 | ~0.82–0.83 | LB `1.00000` |
| House Prices | RMSE (log) | 0.16–0.20 | 0.13–0.15 | ~0.11–0.12 | LB `0.00000` |
| California Housing | RMSE | ~$69k linear | ~$50k RF | ~$47.7k tuned | — |
| Telco Churn | ROC-AUC | 0.83–0.85 | 0.87–0.90 | ~0.90–0.91 | accuracy (73.5% free) |
| Credit Card Fraud | AUPRC | ~0.72 LR | 0.85–0.87 | 0.87+ | accuracy (99.83% free) |
| MNIST | accuracy | 98.5% | 99.0–99.2% | 99.5%+ | CapsNet/ensembles |
| Fashion-MNIST | accuracy | 90–91% | 92–93.5% | 94%+ | CIFAR numbers |
| CIFAR-10 | accuracy | ~75% | 88–91% | 93%+ | pretrained ViT |
| IMDB | accuracy | 85–86% | 88–90% | 94.6% BERT | 97.7% paper claim |
| Olist | business metric | descriptive | cohort analysis | dashboard + recommendations | — |
| RAG | RAGAS faithfulness | 0.6–0.7 | 0.8+ | 0.9+ | other corpora |

---

## ✅ What every project must ship

```
<project>/
├── README.md              # question → data → method → result → limits, plus §0 roles
├── data/                  # raw (git-ignored) + download script or .gitkeep
├── notebooks/
│   ├── 01_eda.ipynb       # 🟦 analyst artifact
│   ├── 02_modeling.ipynb  # 🟩 scientist artifact
│   └── 03_evaluation.ipynb
├── src/
│   ├── data.py            # 🟨 contract: loading + cleaning, importable
│   ├── features.py        # 🟩 feature engineering, importable
│   ├── train.py           # 🟩/🟥 trains + saves the model
│   └── evaluate.py        # 🟩 scores the saved model on the held-out set
├── models/                # .joblib / .pt artifacts (small only)
├── reports/
│   ├── figures/           # 🟦 the plots your README embeds
│   └── results.md         # 🟩 your scores + a row in the comparison table
└── requirements.txt       # 🟨 pinned environment
```

1. **A held-out test set you never tuned on** — tune on validation, score once on test.
2. **A baseline you beat** — dummy/mean/linear first, always.
3. **A number in `reports/results.md`**, next to the reference bands.
4. **A stated limitation** — who this fails for, what data is missing.
5. **Reproducibility** — fixed seeds, pinned requirements, one command to retrain.
6. **At least two role artifacts** — e.g. analyst memo + scientist model, or engineer schema + ML engineer endpoint.

---

## 🔗 Related

- **[`REVIEW.md`](../REVIEW.md)** — the grading rubric (100 points, eight axes, automatic deductions, band gate) for submitted projects.
- **[`SUBMISSION_TEMPLATE.md`](../SUBMISSION_TEMPLATE.md)** — copy this into your project as `README.md`; it mirrors the rubric field for field.
- **[Learning Resources](../Learning%20Resources/README.md)** — the prerequisite material for every track, with a recommended study order.
- **[`Data analysis using python/Guides`](../Data%20analysis%20using%20python/Guides)** — the EDA checklist and chart-selection guide used in 01–05.
- **[`data-analysis/`](../data-analysis/)** — the complete Data Analysis roadmap and five analyst projects (SQL, cohorts, A/B tests, funnels, data quality).
- **[`automation/`](../automation/)** — the Automation roadmap and five runnable projects (file organizer, price tracker, Excel report, email digest, scheduled monitor).
- **[`data-engineering/`](../data-engineering)** — data models and SQL behind 05, 08, 09.
- **[`Libraries/`](../Libraries)** — NumPy, Pandas, Matplotlib/Seaborn references used everywhere.
