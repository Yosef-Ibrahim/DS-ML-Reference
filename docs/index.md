# DS-ML-Reference

**Author:** Youssef Ibrahim Mohamed Soliman  
**GitHub:** https://github.com/Yosef-Ibrahim  
**Email:** youssefibrahimelisely@gmail.com  
**Phone:** 01119834356

> A structured, example-driven reference for Data Analysis, Data Science,
> Machine Learning, Deep Learning, Agentic AI, Data Engineering, and Automation.

## 🚀 Start here

**New here? Three steps:**

1. **Pick your track** in the table in §3 below.
2. **Open that track's roadmap** — the modules are in order, with the output and time for each.
3. **Build the projects** — each one has a brief, runnable code, and a checklist.

**Where am I? Where next?** Every main page opens with a *You are here* block:
the track you are in, what to read before it, and the next link to click.
Inside a track, the normal path is:

```text
Track overview (README) → Roadmap → Module 01 → … → Projects
```

Folders that start with a number (`01-`, `02-`, …) are read in number order.

**Quick links**

| I want to… | Open |
|---|---|
| Start as a data analyst | [`data-analysis/`](./data-analysis/) → [Roadmap](./data-analysis/Data_Analysis_Roadmap.md) |
| Start with Python EDA | [`Data analysis using python/Guides/`](<./Data analysis using python/Guides/>) |
| Learn the math first | [`data-science/`](./data-science/) |
| Train models | [`machine-learning/`](./machine-learning/) |
| Build data pipelines | [`data-engineering/Data_Engineering_Roadmap.md`](./data-engineering/Data_Engineering_Roadmap.md) |
| Build AI agents | [`agentic-ai/`](./agentic-ai/) |
| Automate a task | [`automation/`](./automation/) → [Roadmap](./automation/Automation_Roadmap.md) |
| Pick a project | [`projects/README.md`](./projects/README.md) → [CURRICULUM](./projects/CURRICULUM.md) |
| Find a course or video | [`Learning Resources/`](<./Learning%20Resources/README.md>) |
| See who to follow | [Who to follow](https://yosef-ibrahim.github.io/DS-ML-Reference/who-to-follow/) (docs site) |

## 1. What happened in this repository?

This repository started as a collection of course PDFs, slide decks, notebooks,
and small exercises. It is being converted into a public learning reference
without throwing away the original teaching material:

1. **Source preservation:** PDFs, PPTX files, datasets, and original notebooks
   remain available in the normalized source folders so every explanation can be
   traced back to the material it came from.
2. **Curriculum separation:** unrelated subjects are no longer mixed together.
   Linear algebra and statistics support the Data Science foundation; classical
   Machine Learning and Deep Learning live in the modeling track; Data
   Engineering remains its own sequential curriculum.
3. **Readable conversion:** every important source group gets a Markdown guide
   explaining the concepts, formulas, workflow, file mapping, prerequisites,
   practical use, and any correction made to the source.
4. **Runnable learning:** when a topic is computational, matching Python and/or
   notebook examples are provided. Cloud and service-dependent material is
   documented honestly rather than pretending it can run without credentials.
5. **Progressive learning:** each track has a recommended order, so a learner
   knows what to study first and why a later folder depends on an earlier one.

## 2. Repository architecture

```text
DS-ML-Reference/
├── README.md
├── Libraries/
├── Data analysis using python/          # EDA guides + one worked case study
│   ├── Guides/
│   └── Medical risk eda/
├── data-analysis/                       # Complete analyst track: 12-module roadmap + 5 runnable projects
│   ├── README.md
│   ├── Data_Analysis_Roadmap.md
│   └── projects/01-retail-sales-analysis/ … 05-data-quality-audit/
├── automation/                          # Automation track: 12-module roadmap + 5 runnable projects
│   ├── README.md
│   ├── Automation_Roadmap.md
│   └── projects/01-file-organizer/ … 05-scheduled-health-monitor/
├── data-science/
│   ├── README.md
│   ├── linear-algebra/
│   │   ├── README.md
│   │   ├── Linear_Algebra_Reference.md
│   │   └── pdfs/
│   └── statistics/
│       ├── README.md
│       ├── Statistics_Reference.md
│       └── pdfs/
├── machine-learning/
│   ├── README.md
│   ├── iti/                         # One complete classical ML curriculum
│   │   ├── foundations/
│   │   ├── supervised/
│   │   ├── unsupervised/
│   │   ├── evaluation/
│   │   ├── projects/
│   │   ├── examples/
│   │   └── reference/
│   └── deep-learning/               # ANN and CNN curriculum
│       ├── README.md
│       ├── ann/
│       ├── cnn/
│       └── reference/
├── data-engineering/
│   ├── Data_Engineering_Roadmap.md
│   ├── 01-fundamentals/ ... 15-performance-tricks/
│   └── projects/
├── agentic-ai/
│   ├── README.md
│   ├── overview.md
│   ├── resources.md
│   ├── workflow.md
│   └── projects/
│       ├── 01-rag-hr-assistant/
│       ├── 02-analysis-agent-chatbi/
│       └── 03-deep-research-agent/
├── projects/                          # Cross-track project index
│   ├── CURRICULUM.md                  # Track matrix, roles, gated prerequisites
│   └── 01-titanic-survival/ … 10-ship-it-deployment/
├── Learning Resources/                # Master course index, every link verified
├── REVIEW.md                          # 100-point grading rubric
├── SUBMISSION_TEMPLATE.md             # Copy into your project as README.md
└── (original source drops removed after normalization)
```

The original source drops were used as input and then removed from the public
root after normalization. This avoids four competing copies of the same
curriculum. Source PDFs, slide decks, datasets, and selected notebooks that are
needed for provenance remain in the relevant `pdfs/`, `reference/`, `data/`, and
`notebooks/` directories beside the normalized explanations. The guides retain
the original filenames and source mapping so credits and traceability are not
lost.

## 3. Which track should I follow?

| Track | Start here | What it answers |
|---|---|---|
| Data Analysis (EDA workshop) | [`Data analysis using python/Guides/`](<./Data analysis using python/Guides/>) | How do I inspect, clean, summarize, and communicate data in Python? |
| Data Analysis (full track) | [`data-analysis/Data_Analysis_Roadmap.md`](./data-analysis/Data_Analysis_Roadmap.md) | What do I study, in what order, and what do I build as an analyst — Excel, SQL, pandas, statistics, BI dashboards? |
| Data Science foundations | [`data-science/`](./data-science/) | What mathematical and statistical ideas make modeling reliable? |
| Machine Learning | [`machine-learning/`](./machine-learning/) | How do I train, evaluate, compare, and deploy predictive models? |
| Machine Learning + Deep Learning | [`machine-learning/`](./machine-learning/) | How do I prepare data, train/evaluate classical models, then progress to ANN/CNN? |
| Data Engineering | [`data-engineering/Data_Engineering_Roadmap.md`](./data-engineering/Data_Engineering_Roadmap.md) | How do I build reliable systems that collect, transform, store, and serve data? |
| Agentic AI | [`agentic-ai/`](./agentic-ai/) | How do I build RAG, ChatBI, and deep-research agents with tools, memory, and evaluation? |
| Automation | [`automation/Automation_Roadmap.md`](./automation/Automation_Roadmap.md) | How do I make a recurring task run reliably and on time — scripts, scraping, scheduling, n8n, GitHub Actions? |

### Recommended complete order

```text
Python → NumPy/Pandas → Data Analysis (full track: Excel → SQL → pandas → statistics → BI)
       → Linear Algebra → Statistics
       → Classical Machine Learning → Deep Learning
       → Agentic AI (RAG → ChatBI → Deep Research)
       → Data Engineering in parallel for production systems
       → Automation (scripts → scraping → scheduling → CI → no-code workflows)
```

Linear algebra explains vectors, matrices, transformations, and optimization.
Statistics explains distributions, variability, correlation, regression, and
uncertainty. Together they make model behavior understandable instead of
turning machine learning into a collection of APIs.

## 4. Data Science foundations

### Linear Algebra

The [`linear-algebra/`](./data-science/linear-algebra/) track reorganizes the
seven ITI PDFs into a progression:

1. Linear equations and geometric interpretation.
2. Vectors, vector operations, and geometric meaning.
3. Matrices and matrix operations.
4. Solving linear systems with inverses and elimination.
5. Special cases: no solution, one solution, and infinitely many solutions.
6. Eigenvalues and eigenvectors.

The guide connects each idea to feature representations, transformations,
least-squares regression, PCA, and neural-network layers.

### Statistics

The [`statistics/`](./data-science/statistics/) track converts the eleven ITI
lessons into:

1. Data description and graph selection.
2. Quartiles and interquartile range.
3. Variance, standard deviation, and z-scores.
4. Correlation and Pearson's coefficient.
5. Regression lines, best fit, and regression analysis.

The guide distinguishes association from causation, explains outlier handling,
and shows why statistical assumptions must be checked before trusting a metric.

## 5. Machine Learning and Deep Learning

The Machine Learning track is organized by the modeling problem rather than by
the accidental order of the source files:

- **Foundations and preprocessing:** train/test split, scaling, encoding,
  pipelines, leakage prevention, and reproducibility.
- **Supervised learning:** linear and polynomial regression, regularization,
  logistic regression, KNN, decision trees, ensembles, Naive Bayes, and SVM.
- **Unsupervised learning:** clustering, PCA, dimensionality reduction, and
  interpretation without labels.
- **Evaluation:** confusion matrices, precision/recall, ROC-AUC, regression
  error metrics, cross-validation, overfitting, and model selection.
- **Deep Learning:** ANN fundamentals, forward/backward propagation, activation
  functions, optimization, regularization, CNN convolution/pooling, and image
  workflows.

The [Machine Learning README](./machine-learning/README.md) maps the ITI
documents and notebooks to those categories. The [Deep Learning README](./machine-learning/deep-learning/README.md)
does the same for ANN and CNN sessions, datasets, and corrected runnable
examples.

## 6. Data Engineering

The [Data Engineering Roadmap](./data-engineering/Data_Engineering_Roadmap.md)
is a sequential 15-module curriculum:

| Stage | Outcome |
|---:|---|
| 01–03 | Concepts, data modeling, relational databases, and SQL |
| 04–07 | Advanced SQL, Python, Pandas, and performance-aware tabular work |
| 08–10 | Visualization, database/API integration, and pipeline orchestration |
| 11–13 | Spark, cloud foundations, and Azure data engineering |
| 14–15 | MLflow, optimization, and production readiness |

The [`data-engineering/projects/`](./data-engineering/projects/) suite applies
the curriculum to batch ETL, real-time fraud detection, and a cloud lakehouse.
Each project includes architecture, study checkpoints, source code, and a local
execution path.

Use the [`Projects Index`](./projects/README.md) to compare projects across
Data Engineering, Machine Learning, Agentic AI, and Data Analysis without searching through
lesson folders.

## 6b. Agentic AI

The [Agentic AI track](./agentic-ai/) covers LLM agents with tools, memory,
retrieval, and evaluation loops:

- **RAG HR Assistant:** PDF chunking, ChromaDB retrieval, cited answers, and "I don't know" discipline.
- **Analysis Agent (ChatBI):** NL-to-SQL with views/procedures/functions, safe execution, charts, and business reports.
- **Deep Research Agent:** Firecrawl research, reflexion, knowledge graph, SWOT, and scored opportunities.

Start from [`agentic-ai/overview.md`](./agentic-ai/overview.md), pick videos in
[`agentic-ai/resources.md`](./agentic-ai/resources.md) (including Bakrianoo Mini-RAG),
then work through [`agentic-ai/projects/`](./agentic-ai/projects/) Level 1 → 3 with
[`agentic-ai/workflow.md`](./agentic-ai/workflow.md) for logging, Docker, and evaluation.

## 6c. Learning resources, graded projects, and peer review

Three files turn the curriculum into something a stranger can actually join:

| File | What it gives you |
|---|---|
| [`Learning Resources/README.md`](<./Learning%20Resources/README.md>) | One master index of free courses, grouped §1–§11 (math, Python, SQL/EDA, ML, DL, GenAI, cloud, Docker, deployment). Every external link was fetched and checked; a *Gaps* table records what is still thin. |
| [`projects/CURRICULUM.md`](./projects/CURRICULUM.md) | Ten end-to-end projects (Titanic → fraud → image ladder → Olist SQL → RAG → shipping a model) with the real dataset link, an A→Z phase plan, the evaluation protocol, **sourced reference results** to beat, and the band your score should land in. Each sheet opens with §0: the tracks it feeds, the roles involved, and the gated prerequisites. |
| [`REVIEW.md`](./REVIEW.md) + [`SUBMISSION_TEMPLATE.md`](./SUBMISSION_TEMPLATE.md) | How a submitted project is graded: 100 points over eight axes, automatic deductions for leakage and dishonest metrics, and a band gate that checks your number against the reference table. Copy the template into your project as its `README.md`. |

**The loop:** pick a project → check §0 prerequisites → build → record the number in
`reports/results.md` → submit → get the score, the deduction (if any), and the one fix
that matters most. `.gitignore` keeps model artifacts, archives, and secrets out of a
submission so nothing inflated sneaks into the review.

## 6d. Data Analysis track (complete curriculum)

The [`data-analysis/`](./data-analysis/) folder is the structured analyst path,
separate from the Python EDA workshop in `Data analysis using python/`:

- **[`Data_Analysis_Roadmap.md`](./data-analysis/Data_Analysis_Roadmap.md)** — 12 modules,
  in order: the question → Excel → SQL part 1 → SQL part 2 (CTEs, windows) → Python/pandas →
  data cleaning → statistics for analysts (A/B tests) → visualisation & storytelling →
  analyst workflows (funnel, cohort, RFM) → analytics engineering (dbt) → BI dashboards → portfolio.
  Each module lists its output, checkpoint, time, and verified resources.
- **Five runnable projects** in [`data-analysis/projects/`](./data-analysis/projects/):
  retail sales analysis, cohort retention, A/B test readout, funnel conversion, and a data
  quality audit. Each ships seeded sample data, code, tests where relevant, and a generated
  `reports/results.md` with the numbers from the sample run.

## 6e. Automation track

The [`automation/`](./automation/) folder teaches reliable automation:

- **[`Automation_Roadmap.md`](./automation/Automation_Roadmap.md)** — 12 modules:
  mindset → Python for automation → files/batch → Excel/CSV/PDF/email → web scraping & APIs →
  browser automation (Playwright) → scheduling (cron, Task Scheduler, n8n, Power Automate) →
  reliability, tests, secrets → Git/CI & GitHub Actions → Docker → low-code/RPA choices → capstone.
- **Five runnable projects** in [`automation/projects/`](./automation/projects/):
  file organizer CLI (dry-run + manifest + undo), price tracker (HTML fixture + alert + tests),
  Excel report generator (formulas + charts), email digest (dry-run `.eml` + SMTP send),
  and a scheduled health monitor (GitHub Actions cron + n8n workflow template).

## 7. File-format policy

| File | Role |
|---|---|
| `.md` | Detailed explanation, source mapping, formulas, decisions, and checklists |
| `.py` | Headless executable reference for local experimentation |
| `.ipynb` | Interactive explanation with Markdown and code cells |
| `.sql` | Database schema, transformations, and analytical queries |
| `.pdf` / `.pptx` | Preserved source material, not silently replaced |
| Dataset files | Small teaching inputs kept beside the example that uses them |

Not every conceptual file receives artificial code. A mathematical explanation
or cloud architecture guide remains Markdown-only when adding a script would
hide important assumptions or require an external service.

## 8. Validation and trust

Generated notebooks are checked as valid JSON, Python references are compiled
and locally executed where dependencies permit, SQL examples are tested against
SQLite when compatible, and relative Markdown links are audited. Optional
libraries such as TensorFlow, PySpark, Airflow, and MLflow are imported lazily
or documented as prerequisites; no credentials are stored in the repository.

When a source contains a wrong variable, malformed notebook cell, misleading
assumption, or incomplete section, the cleaned guide records an explicit
`⚠️ Correction` note rather than silently changing history.

## 📬 Contributing

Have an addition, correction, or better example for ML, Data Science, Data
Analysis, or Data Engineering? Please contact:

- **Youssef Ibrahim Mohamed Soliman**
- 📱 01119834356
- 📧 youssefibrahimelisely@gmail.com
- 💻 https://github.com/Yosef-Ibrahim
