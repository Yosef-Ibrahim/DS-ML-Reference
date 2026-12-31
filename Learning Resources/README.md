# 🎓 Learning Resources

> **📍 You are here:** Home → 🎓 Learning Resources  
> **🔙 Before you:** none — this page supports every track  
> **▶️ Next step:** follow the **Recommended Study Order** below, then open the track it points to

Every external course link used to build this repo, organised by **stage** rather than by the order they were collected.
Each section says which folder of this repo the material supports, so a video course and the written reference sit next to each other.

**Legend**

| Icon | Meaning |
|---|---|
| 🎬 | Single video / full course |
| 📺 | Playlist (follow in order) |
| 👤 | Channel (many playlists — pick per topic) |
| 🧪 | Interactive course / exercise site (practise in the browser) |
| 🇪🇬 | Arabic explanation |
| 🇬🇧 | English explanation |

---

## 🧭 Recommended Study Order

The topics build on each other. This is the order that avoids gaps:

| # | Stage | Repo folder it feeds | Start with |
|---|---|---|---|
| 1 | **Math** — linear algebra, calculus, statistics, probability | [`Linear Algebra ITI/`](../Linear%20Algebra%20ITI), [`Statistics ITI/`](../Statistics%20ITI) | §1 |
| 2 | **Python & Data Structures** | [`Libraries/`](../Libraries), [`Machine Learning and Deep Learning/Sessions/Python`](../Machine%20Learning%20and%20Deep%20Learning/Sessions) | §2 |
| 3 | **Git & GitHub** | (repo workflow — nothing in-tree yet) | §3 |
| 4 | **Data Analysis** — EDA, visualisation, SQL, feature engineering | [`Data analysis using python/`](../Data%20analysis%20using%20python), [`Data Engineering/03-sql/`](../data-engineering/03-sql) | §4 |
| 5 | **Machine Learning** | [`Machine learning ITI/`](../Machine%20learning%20ITI), [`Machine Learning and Deep Learning/Sessions/Machine Learning`](../Machine%20Learning%20and%20Deep%20Learning/Sessions) | §5 |
| 6 | **Deep Learning** | [`Machine Learning and Deep Learning/Sessions/Deep Learning`](../Machine%20Learning%20and%20Deep%20Learning/Sessions) | §6 |
| 7 | **Generative AI & LLMs** | (no folder yet — see *Gaps*) | §7 |
| 8 | **Docker → Cloud → Deployment** | [`Data Engineering/`](../data-engineering) | §8–§10 |
| 9 | **Automation & workflow tools** | [`automation/`](../automation) | §12 |
| — | **General channels** to keep in the background | all of the above | §11 |

> Git (§3) is small and self-contained: it is safe to do it *between* §2 and §4, or as a side task while studying §2.

---

## 1️⃣ Math

### Linear Algebra

| Type | Resource | Notes |
|---|---|---|
| 👤🇪🇬 | **[Elgouhary AI](https://www.youtube.com/@Elgouhary-AI)** | Arabic math/AI channel. Use for a fast Arabic pass over vectors, matrices, eigenvalues before the ITI PDFs. |
| 📺🇬🇧 | **[Linear Algebra — Khan Academy](https://www.youtube.com/playlist?list=PLFD0EB975BA0CC1E0)** | Matches [`Linear Algebra ITI/Linear Algebra/`](../Linear%20Algebra%20ITI) file by file (equations → vectors → matrices → inverse → eigenvectors). |

### Calculus

| Type | Resource | Notes |
|---|---|---|
| 📺🇬🇧 | **[Calculus — Khan Academy](https://www.youtube.com/playlist?list=PL19E79A0638C8D449)** | Derivatives, integrals, limits. The minimum needed for gradients/optimisation in §5–§6. |

### Statistics & Probability

| Type | Resource | Notes |
|---|---|---|
| 📺🇬🇧 | **[Statistics — Khan Academy](https://www.youtube.com/playlist?list=PL1328115D3D8A2566)** | Pairs with [`Statistics ITI/Statistics/`](../Statistics%20ITI) — graphs, IQR, variance, z-score, correlation, regression. |
| 📺🇬🇧 | **[Probability — Khan Academy](https://www.youtube.com/playlist?list=PLC58778F28211FA19)** | Counts, conditional probability, Bayes, random variables, distributions. Prerequisite for §5 evaluation metrics. |

### Applied statistics & hypothesis testing

The Khan playlists above give the theory. These take you to the point where you can choose a test, run it, and read the output.

| Type | Resource | Notes |
|---|---|---|
| 📺🇬🇧 | **[Statistics Fundamentals](https://www.youtube.com/playlist?list=PLblh5JKOoLUK0FLuzwntyYI10UQFUhsY9)** — StatQuest | The intuition pass: distributions, sampling, standard error, confidence intervals, hypothesis testing, p-values, t-tests, ANOVA. Watch a topic here first, then the test itself below. |
| 📺🇬🇧 | **[Statistics Course for Data Science / Data Analytics](https://www.youtube.com/playlist?list=PLqzoL9-eJTNBZDG8jaNuhap1C9q6VHyVa)** — MarinStatsLectures | The applied pass, in the order tests are actually used: CI → one-sample t → paired t → Wilcoxon → two-sample t (equal vs unequal variance) → ANOVA + multiple comparisons → chi-square → relative risk / odds ratio → regression → bootstrap and permutation tests. |
| 📺🇬🇧 | **[Inferential Statistics](https://www.youtube.com/playlist?list=PLSQl0a2vh4HDl0hgK8nIBgBjLji5Eu9ar)** — Khan Academy | 39 videos on the machinery under a p-value: sampling distributions, z vs t, chi-square, ANOVA. Free graded exercises on the Khan site. |
| 🧪🇬🇧 | **[Statistics in Python — Scientific Python Lectures](https://lectures.scientific-python.org/packages/statistics/index.html)** — Gaël Varoquaux | The runnable counterpart to the three above: pandas tables → one-sample/two-sample/paired t-tests → ANOVA and post-hoc tests → statsmodels formulas and multiple regression. Every page has a notebook/JupyterLite link, so you type the test rather than watch it. |
| 🎬🇬🇧 | **[A/B Testing — Crash Course with Case Study](https://www.youtube.com/watch?v=KZe0C0Qq4p0)** — freeCodeCamp | The applied end-to-end: hypotheses and primary metric → sample size and power → pooled estimates, test statistics, p-values → full analysis in Python → a portfolio-style case study. |
| 📺🇬🇧 | **[Statistics for Data Science](https://www.youtube.com/playlist?list=PLcQVY5V2UY4LF-eHg0tfTpWHhgpX9XF4S)** — Ryan & Matt Data Science | 48 short videos, each one concept implemented in NumPy/SciPy: distributions, PMF/PDF, confidence intervals, Pearson vs Spearman, kurtosis, sampling. Use it as the code companion to StatQuest's intuition. |

Use this section before you touch thresholds and metrics in [project 04](../Projects/04-telco-churn/) and [project 05](../Projects/05-credit-card-fraud/), and before reading p-values in the [`Statistics ITI/`](../Statistics%20ITI) PDFs.

---

## 2️⃣ Python & Data Structures

| Type | Resource | Notes |
|---|---|---|
| 🎬🇪🇬 | **[Python — The Basics, Part 1](https://www.youtube.com/watch?v=XKQaCF_Om8o)** — بالعربي Big Data | Syntax, types, control flow. Do this before touching NumPy/Pandas. |
| 🎬🇪🇬 | **[Python — The Basics, Part 2](https://www.youtube.com/watch?v=mlbe7Vxr7yA)** — بالعربي Big Data | Functions, data structures, files, comprehensions. |
| 🎬🇪🇬 | **[Data Structures Full Course (5 h) — Python](https://www.youtube.com/watch?v=H-bJkwhOBDM)** — Tariq Elouzeh | Arrays, linked lists, stacks, queues, trees, hashing, complexity. |

After these three, move to the library references: [`Libraries/NumPy`](../Libraries/NumPy), [`Libraries/Pandas`](../Libraries/Pandas), [`Libraries/Matplotlib and Seaborn`](../Libraries/Matplotlib%20and%20Seaborn).

### Data libraries — NumPy, Pandas, Matplotlib, Seaborn

| Type | Resource | Notes |
|---|---|---|
| 🎬🇬🇧 | **[Data Analysis with Python — Full Course](https://www.youtube.com/watch?v=r-uOLxNrNk8)** — freeCodeCamp | The one to start with: reading CSVs/SQL/Excel, NumPy arrays, Pandas DataFrames, Matplotlib + Seaborn, ending in a clean → visualise → report workflow. Ships its Jupyter notebooks, so run [`Libraries/`](../Libraries) alongside it. |
| 🎬🇬🇧 | **[Complete Python NumPy Tutorial](https://www.youtube.com/watch?v=GB9ByFAIAH4)** — Keith Galli | Arrays, indexing/slicing, math, broadcasting, statistics, reshaping — maps almost 1:1 onto [`NumPy_Reference.md`](../Libraries/NumPy/NumPy_Reference.md). |
| 🎬🇬🇧 | **[Complete Python Pandas Data Science Tutorial (2025 edition)](https://www.youtube.com/watch?v=2uvysYbKdjM)** — Keith Galli | DataFrames, loading CSV/Excel/Parquet, filtering, groupby, merging, dates — the practical counterpart to [`Pandas_Reference.md`](../Libraries/Pandas/Pandas_Reference.md). |
| 📺🇬🇧 | **[Data Analysis with Python — 6-part live course](https://www.youtube.com/playlist?list=PLWKjhJtqVAblvI1i46ScbKV2jH1gdL7VQ)** — freeCodeCamp | For a week-by-week pace: Python basics → functions/files → NumPy → Pandas → Matplotlib/Seaborn → an EDA case study. |
| 📺🇬🇧 | **[Data analysis in Python with pandas](https://www.youtube.com/playlist?list=PL5-da3qGB5ICCsgW1MxlZ0Hq8LL5U3u9y)** — Data School | 38 short "how do I…" videos, each on a real dataset. Use as a lookup when a reference doc isn't enough, not as a course. |

---

## 3️⃣ Git & GitHub

| Type | Resource | Notes |
|---|---|---|
| 🎬🇪🇬 | **[Git and GitHub](https://www.youtube.com/watch?v=Q6G-J54vgKc)** — بالعربي Big Data | One video: init, commit, branches, remotes, pull requests. Enough to run this repo's workflow. |

---

## 4️⃣ Data Analysis — EDA & SQL

| Type | Resource | Notes |
|---|---|---|
| 🎬🇪🇬 | **[Exploratory Data Analysis using Python](https://www.youtube.com/watch?v=KeVlGtU8Zjs)** — بالعربي Big Data | Pairs directly with [`EDA_Methods_Reference.md`](../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) and the [Medical Risk EDA](../Data%20analysis%20using%20python/Medical%20risk%20eda) case study. |
| 🎬🇪🇬 | **[SQL for Data Analysis](https://www.youtube.com/watch?v=kb-_GbpH3sQ)** — بالعربي Big Data | Pairs with [`SQL_Reference.md`](../data-engineering/03-sql/SQL_Reference.md). Watch after the data-modeling step. |
| 📄🇬🇧 | **[Data Analysis Roadmap — 12 modules](../data-analysis/Data_Analysis_Roadmap.md)** | The structured analyst path (Excel → SQL → pandas → statistics → BI → portfolio) with a verified resource table in every module. |
| 🧪🇬🇧 | **[pandas — Kaggle Learn](https://www.kaggle.com/learn/pandas)** · **[Data Cleaning](https://www.kaggle.com/learn/data-cleaning)** · **[Data Visualization](https://www.kaggle.com/learn/data-visualization)** | Interactive, graded pandas/cleaning/Seaborn courses that pair with the roadmap modules 05, 06, and 08. |
| 📄🇬🇧 | **[10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)** · **[SciPy docs](https://docs.scipy.org/doc/scipy/)** · **[statsmodels docs](https://www.statsmodels.org/stable/index.html)** | Official references for pandas, `scipy.stats` tests, and regression. |

### Feature engineering (the bridge into §5)

| Type | Resource | Notes |
|---|---|---|
| 📺 | **[Feature Engineering — 23 videos](https://www.youtube.com/playlist?list=PLKnIA16_RmvYXWH_E6PuVLLHHTWXwwDN7)** — CampusX | The systematic course: what feature engineering is → standardisation vs normalisation → ordinal/label/one-hot encoding → `ColumnTransformer` → pipelines → log/Box-Cox/Yeo-Johnson transforms → binning and discretisation. It ends exactly where [project 02](../Projects/02-house-prices-ames/) begins. |
| 📺 | **[Feature Engineering](https://www.youtube.com/playlist?list=PLZoTAELRMXVPwYGE2PXD3x0bfKnR0cJjN)** — Krish Naik | Encoding and scaling walkthroughs on house-price data — more example-driven than systematic; good as a second pass. |
| 🧪🇬🇧 | **[Feature Engineering — Kaggle Learn (~5 h)](https://www.kaggle.com/learn/feature-engineering)** | Interactive and graded: mutual information, creating features with pandas, K-Means feature creation, PCA, target encoding. |

### SQL practice (typing queries, not watching them)

One video is not enough for SQL — these are the practice sets. Do SQLBolt immediately after the video above, then work through one problem set per week.

| Type | Resource | Notes |
|---|---|---|
| 🧪🇬🇧 | **[SQLBolt](https://sqlbolt.com/)** | 18 interactive lessons with graded in-browser exercises (SQLite), no account needed. The best starting point. |
| 🧪🇬🇧 | **[PostgreSQL Exercises](https://pgexercises.com/)** | 71 exercises on one realistic dataset, from basic `SELECT` up to window functions and recursive queries — the depth [`SQL_Reference.md`](../data-engineering/03-sql/SQL_Reference.md) documents. |
| 🧪🇬🇧 | **[sql-practice.com](https://www.sql-practice.com/)** | 69 problems over hospital and Northwind-style databases, SQLite in the browser, no signup. |
| 🧪🇬🇧 | **[HackerRank — SQL](https://www.hackerrank.com/domains/sql)** | 58 graded challenges sorted by topic (basic select → joins → aggregation). Free account; good for measuring progress. |
| 🧪🇬🇧 | **[DataLemur](https://datalemur.com/)** | Interview-style SQL questions (free tier) — the closest thing to what an analyst interview actually asks. |
| 🧪🇬🇧 | **[Intro to SQL — Kaggle Learn (~3 h)](https://www.kaggle.com/learn/intro-to-sql)** | Short BigQuery course with exercises; the fastest way to get comfortable with `GROUP BY`, joins and `WITH`. |

### Data engineering tooling (beyond SQL)

This is the gap between `Data Engineering/03-sql/` and a working pipeline: orchestration, warehouses, batch/streaming and transformation.

| Type | Resource | Notes |
|---|---|---|
| 📺🇬🇧 | **[Data Engineering Zoomcamp — video lectures](https://www.youtube.com/playlist?list=PL3MmuxUbc_hJed7dXYoJw8DoCuVHhGEQb)** + **[course repo](https://github.com/DataTalksClub/data-engineering-zoomcamp)** — DataTalksClub | Free 9-week course, 69 videos, modules in the order a pipeline is built: Docker/Terraform → orchestration → BigQuery warehouse → dbt → PySpark on NYC taxi data → Kafka/Flink streaming. Homework per module and a capstone project. |
| 🎬🇬🇧 | **[Data Engineering Course for Beginners](https://www.youtube.com/watch?v=PHsC_t0j1dU)** — freeCodeCamp | 3 hours, the fast overview before the Zoomcamp: Docker → SQL → building a pipeline from scratch → dbt → cron → Airflow → Airbyte. |
| 🧪🇬🇧 | **[dbt Fundamentals](https://learn.getdbt.com/courses/dbt-fundamentals)** — dbt Labs | Free ~5 h course on the transformation layer: models, sources, tests, documentation, deployment. Do it before the Zoomcamp's analytics-engineering module, or instead of it if you only need dbt. |

---

## 5️⃣ Machine Learning

| Type | Resource | Notes |
|---|---|---|
| 👤🇬🇧 | **[StatQuest with Josh Starmer](https://www.youtube.com/@statquest/playlists)** | 👑 Best single stop for intuition: one playlist per algorithm (regression, trees, boosting, SVM, PCA, clustering). Use it *alongside* the ITI slides, topic by topic. |
| 📺🇬🇧 | **[Machine Learning — Stanford (Andrew Ng)](https://www.youtube.com/playlist?list=PLA89DCFA6ADACE599)** | Classic full course: linear/logistic regression, regularisation, neural nets, SVM, clustering, recommender systems, anomaly detection. |
| 📺 | **[Machine Learning (Undergraduate Course)](https://www.youtube.com/playlist?list=PLJM7jJIw2GC2V9qiQ-CVBOstrEqFFZX3e)** | A second, more academic pass — good for the math behind the algorithms. |

Repo side: [`Machine learning ITI/Machine learning/`](../Machine%20learning%20ITI) (regression → logistic regression → overfitting → confusion matrix → project steps).

### MLOps (after the model works)

Everything above ends with a saved model. This section is what happens to it: tracking, packaging, deploying, monitoring.

| Type | Resource | Notes |
|---|---|---|
| 📺🇬🇧 | **[MLOps Zoomcamp — video lectures](https://www.youtube.com/playlist?list=PL3MmuxUbc_hIUISrluw_A7wDSmfOhErJK)** + **[course repo](https://github.com/DataTalksClub/mlops-zoomcamp)** — DataTalksClub | 43 videos: MLOps maturity model → MLflow experiment tracking and model registry → orchestration → deployment (Flask, batch, streaming) → monitoring with Prometheus/Evidently/Grafana → testing, CI/CD and Terraform. Ends in an end-to-end project. |
| 🎬🇬🇧 | **[Learn MLOps with MLflow and Databricks](https://www.youtube.com/watch?v=tVskbekONlw)** — freeCodeCamp | One-sitting deep dive into MLflow: experiment tracking, model versioning, prompt management, custom evaluation, plus Databricks/Hugging Face integration. |
| 📺🇬🇧 | **[MLOPS](https://www.youtube.com/playlist?list=PLZoTAELRMXVOk1pRcOCaG5xtXxgMalpIe)** — Krish Naik | Four long sessions building one project end to end: pipeline → deployment → CI and model tracking with MLflow. Older than the Zoomcamp, but project-shaped. |

---

## 6️⃣ Deep Learning

| Type | Resource | Notes |
|---|---|---|
| 📺 | **[Master Deep Learning in 6 Days](https://www.youtube.com/playlist?list=PLDubdfRsPMq4)** | Fast, structured sprint — use it first to get the whole picture. |
| 📺 | **[MaharaTech DL](https://www.youtube.com/playlist?list=PLX2D7RnWrLv5iXh-s2yAFJnSyK9YI_Lq2)** — Coursat.ai | Arabic-track deep learning course: ANNs → training → CNNs → RNNs. |
| 📺 | **[Coursat.ai Computer Vision 2020](https://www.youtube.com/playlist?list=PLX2D7RnWrLv5f13RK5XvjZ_BMDKBqWriD)** | CNNs, transfer learning, detection/segmentation — the CV branch. |
| 📺 | **[Coursat.ai NLP 2020](https://www.youtube.com/playlist?list=PLX2D7RnWrLv7qGcUl_MOpC74tH5f30mCC)** | Text preprocessing → embeddings → RNN/Transformer — the NLP branch, and the bridge into §7. |
| 👤 | **[Dr. Khaled Mostafa Elsayed](https://www.youtube.com/@dr.khaledmostafaelsayed7516/playlists)** | Academic lecture series; use for the theory (backprop, optimisation, architectures) behind the playlists above. |

---

## 7️⃣ Generative AI & LLMs

| Type | Resource | Notes |
|---|---|---|
| 📺🇪🇬 | **[How does ChatGPT work? بالعربي](https://www.youtube.com/playlist?list=PLTRDUPO2OmImsAONnZsnQD03yr3CG1wPA)** | Start here: tokens, transformers, pretraining, RLHF — conceptually, in Arabic. |
| 📺🇪🇬 | **[AI & ML & NLP & DL بالعربي](https://www.youtube.com/playlist?list=PLTRDUPO2OmImCOJtCiHS4kLTBYvvn_t3F)** | Same channel's broad sweep — fills conceptual gaps around §5–§6. |
| 👤🇪🇬 | **[Abu Bakr Soliman](https://www.youtube.com/@bakrianoo/playlists)** | Practical Arabic LLM/ML engineering: embeddings, RAG, fine-tuning, serving. |
| 📺 | **[Learn Agentic AI in 6 Days](https://www.youtube.com/playlist?list=PLJM7jJIw2GC1mDtn42OHHeGflEJ6I3fLx)** | Agents: tools, memory, planning, multi-agent patterns. |
| 📺 | **[Building AI Agents](https://www.youtube.com/playlist?list=PLTRDUPO2OmImpgkZL32yXyeex1v92avIT)** | Second pass on agents — implementation-focused, pairs with the playlist above. |

---

## 8️⃣ Cloud

| Type | Resource | Notes |
|---|---|---|
| 👤 | **[Moe Intelligence](https://www.youtube.com/@MoeIntelligence-cloud/playlists)** | Cloud/data-platform playlists — pick by provider once you know which one you need. |
| 🎬🇬🇧 | **[Microsoft Azure AI Fundamentals (AI-901) — freeCodeCamp](https://www.youtube.com/watch?v=rCx4SCd4N-s)** | Full certification course — the fastest structured intro to cloud AI services. |
| 📺🇪🇬 | **[Azure AI Fundamentals Labs — Arabic](https://www.youtube.com/playlist?list=PLPBnj6azlABZFNK142j9BfnGze1mPZ7V0)** — Dr. Ahmed Yousry | Hands-on labs to accompany the AI-901 videos above. |

---

## 9️⃣ Docker & Containers

| Type | Resource | Notes |
|---|---|---|
| 🎬🇪🇬 | **[Docker and Kubernetes](https://www.youtube.com/watch?v=PrusdhS2lmo)** — بالعربي Big Data | Images, containers, compose, then Kubernetes basics. Do this *before* §10. |

---

## 🔟 Deployment, APIs & Distributed Systems

| Type | Resource | Notes |
|---|---|---|
| 👤 | **[Mahmoud Ahmed](https://www.youtube.com/@MahmoudAhmed6/playlists)** | Deployment, API building and distributed-systems playlists — the "get the model out of the notebook" stage, after §5–§9. |

### FastAPI & model serving

| Type | Resource | Notes |
|---|---|---|
| 📺 | **[FastAPI for Machine Learning](https://www.youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ)** — CampusX | 13 videos written for this exact job: what an API is → FastAPI setup → path/query params → Pydantic validation → serving an ML model → improving the endpoint → Dockerising it. Follow it alongside [project 10](../Projects/10-ship-it-deployment/). |
| 🎬🇬🇧 | **[Build a Machine Learning API with FastAPI & scikit-learn](https://www.youtube.com/watch?v=dmUtafXB5aw)** — Onur Baltaci | Short and practical: train and export a model, one `/predict` endpoint, then a batch endpoint. The minimum viable version of project 10. |
| 🎬🇬🇧 | **[FastAPI Course for Beginners](https://www.youtube.com/watch?v=tLKKmouUams)** — freeCodeCamp | API fundamentals only (path/query parameters, request body, PUT/DELETE) — start here if you have never written an API at all. |
| 🧪🇬🇧 | **[FastAPI — Tutorial User Guide](https://fastapi.tiangolo.com/tutorial/)** — official docs | The reference to keep open while building: request bodies, dependencies, error handling, testing, deployment. |

---

---

## 1️⃣2️⃣ Automation & Workflow Tools

Supports the [Automation Roadmap](../automation/Automation_Roadmap.md) and
[`automation/projects/`](../automation/projects/). Every link below was opened
and checked (HTTP 200).

| Type | Resource | Notes |
|---|---|---|
| 📄🇬🇧 | **[Automate the Boring Stuff with Python (3rd ed.)](https://automatetheboringstuff.com/3e/)** — Al Sweigart | Free online book and the best starting point: Python basics → files & folders → regex → CSV/JSON → Excel → email → web scraping → GUI automation. |
| 📄🇬🇧 | **[pathlib docs](https://docs.python.org/3/library/pathlib.html)** · **[argparse docs](https://docs.python.org/3/library/argparse.html)** · **[logging HOWTO](https://docs.python.org/3/howto/logging.html)** · **[csv docs](https://docs.python.org/3/library/csv.html)** | The stdlib tools that make a script a reliable CLI: paths, flags, logs, CSV. |
| 📄🇬🇧 | **[Requests docs](https://requests.readthedocs.io/en/latest/)** · **[Beautiful Soup docs](https://beautiful-soup-4.readthedocs.io/en/latest/)** | HTTP and HTML parsing for scraping and public APIs. Always prefer an official API; respect `robots.txt`. |
| 📄🇬🇧 | **[Playwright for Python](https://playwright.dev/python/)** | Browser automation: locators, waits, forms, downloads, login state, traces. Needs browser binaries (~100–300 MB). |
| 📄🇬🇧 | **[openpyxl docs](https://openpyxl.readthedocs.io/en/stable/)** · **[email examples](https://docs.python.org/3/library/email.examples.html)** · **[smtplib docs](https://docs.python.org/3/library/smtplib.html)** | Excel reports with formulas/charts, and HTML+text email with attachments. |
| 📄🇬🇧 | **[urllib.request](https://docs.python.org/3/library/urllib.request.html)** | Stdlib HTTP client used by the health monitor (no dependency needed). |
| 📄🇬🇧 | **[schedule docs](https://schedule.readthedocs.io/en/stable/)** · **[crontab.guru](https://crontab.guru/)** | In-process scheduling for Python, and an interactive cron expression explainer. |
| 📄🇬🇧 | **[n8n docs](https://docs.n8n.io/)** + **[n8n courses](https://docs.n8n.io/courses/)** | Low-code workflow automation (self-hostable): triggers, HTTP, IF, Code, credentials, error workflows. |
| 📄🇬🇧 | **[Power Automate docs](https://learn.microsoft.com/en-us/power-automate/)** — Microsoft Learn | Microsoft 365 workflow automation: scheduled cloud flows, connectors, approvals, desktop flows (RPA). |
| 📄🇬🇧 | **[GitHub Actions docs](https://docs.github.com/en/actions)** + **[quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart)** | CI and scheduled workflows: cron, secrets, artifacts, least-privilege permissions. |
| 📄🇬🇧 | **[pytest docs](https://docs.pytest.org/en/stable/)** | Tests with `tmp_path`, fixtures and parametrized edge cases. |

Repo side: [`automation/Automation_Roadmap.md`](../automation/Automation_Roadmap.md)
(12 modules) and five runnable projects in [`automation/projects/`](../automation/projects/).

## 1️⃣1️⃣ General Channels (reference shelf, not a course)

| Channel | Use it for |
|---|---|
| **[Krish Naik](https://www.youtube.com/@krishnaik06/playlists)** | End-to-end project walkthroughs, MLOps, interview-style explanations. |
| **[freeCodeCamp](https://www.youtube.com/@freecodecamp)** | Long full-length courses on anything (Python, SQL, Docker, Azure, ML) — search inside the channel, don't watch chronologically. |
| **[Ahmed Yousry](https://www.youtube.com/@ahmedyousry609/playlists)** | Arabic cloud/AI playlists; his Azure labs playlist is already placed in §8. |

---

## 🔧 What Needed Rearranging (and what changed)

The original list was grouped by topic, but by *what the link is called*, not by *what it teaches* or *when it is needed*. Fixes applied above:

| Issue in the original grouping | Arrangement made |
|---|---|
| **Git was first**, before Python and math. | Moved to §3 — after Python, before Data Analysis. It has no prerequisites, so it can also be done as a side task. |
| **Math was listed after Data Structures**, but linear algebra/statistics are prerequisites for ML. | Moved to §1, the first stage, and mapped to the two ITI PDF folders that are already in the repo. |
| Four maths playlists were bare IDs with no labels. | Identified and labelled: **Linear Algebra, Calculus, Statistics, Probability** (all Khan Academy). |
| **Three channel links** (`StatQuest`, `freeCodeCamp`, `Ahmed Yousry`, plus `Krish Naik`) sat inside specific topics. | StatQuest kept in §5 (it is effectively an ML curriculum); the genuinely cross-cutting ones moved to §11. |
| **Ahmed Yousry's channel** was under "Good Channels", but his actual playlist here is Azure labs. | The *playlist* is placed in §8 Cloud; the *channel* stays in §11. |
| **Docker was its own section** after Cloud, and "APIs/Distributed" was separate from it. | Merged into one delivery stage: Docker (§9) → Cloud (§8) → Deployment/APIs (§10). Containers are a prerequisite for both. |
| Playlists with no author were ambiguous. | Every entry now records its channel/author, so duplicates across channels are visible. |
| Two playlists (`Coursat.ai CV`, `Coursat.ai NLP`) were under generic "Deep Learning". | Kept in §6 but marked as the **CV** and **NLP** branches; NLP is explicitly the bridge to §7. |

## 🕳️ Gaps

### ✅ Closed

All seven gaps are now covered. Every link was opened and checked (HTTP 200), and each YouTube title/channel below was read from the page itself rather than assumed.

| Gap | Now covered by | Where |
|---|---|---|
| **NumPy / Pandas / Matplotlib-Seaborn** | freeCodeCamp's full data-analysis course, dedicated NumPy and Pandas courses (Keith Galli), the 6-part live course, Data School's 38-video pandas series | §2 → *Data libraries* |
| **Applied statistics & hypothesis testing** | StatQuest (intuition), MarinStatsLectures (CI → t-tests → ANOVA → chi-square → bootstrap), Khan's inferential statistics | §1 → *Applied statistics* |
| **Applied statistics *in Python*** | Scientific Python Lectures — *Statistics in Python* (scipy/statsmodels, runnable), freeCodeCamp's A/B-testing case study, Ryan & Matt's NumPy/SciPy stats series | §1 → *Applied statistics* |
| **Feature engineering** | CampusX's 23-video course, Krish Naik's encoding/scaling series, Kaggle's interactive course | §4 → *Feature engineering* |
| **SQL practice** | SQLBolt, PostgreSQL Exercises, sql-practice.com, HackerRank, DataLemur, Kaggle Intro to SQL | §4 → *SQL practice* |
| **Data Engineering tooling** | DataTalksClub **Data Engineering Zoomcamp** (69-video playlist + repo), freeCodeCamp's 3-hour DE course, dbt Labs' *dbt Fundamentals* | §4 → *Data engineering tooling* |
| **MLOps** | DataTalksClub **MLOps Zoomcamp** (43-video playlist + repo), freeCodeCamp's MLflow/Databricks course, Krish Naik's MLOPS series | §5 → *MLOps* |
| **FastAPI / model serving** | CampusX *FastAPI for Machine Learning* (13 videos, serving + Docker), Onur Baltaci's scikit-learn API tutorial, freeCodeCamp's FastAPI course, the official tutorial | §10 → *FastAPI & model serving* |

### ⏳ Still thin

Covered, but only at one level — the next things worth hunting for:

- **Advanced SQL / query performance** — the practice sets teach correctness, not `EXPLAIN`, indexing or tuning.
- **Data quality & testing** — Great Expectations and dbt tests appear only as single modules inside the Zoomcamps.
- **Feature stores / production feature pipelines** — the feature-engineering material stops at the notebook; nothing covers training/serving skew beyond [project 10](../Projects/10-ship-it-deployment/)'s checklist.
- **LLM evaluation & RAG ops** — [project 09](../Projects/09-rag-llm-assistant/) links the RAGAS docs, but there is no course on evaluating or operating LLM systems.
- **Specialisations past intro level** — §6 has intro CV/NLP playlists and nothing on modern detection/segmentation or training transformers from scratch.
